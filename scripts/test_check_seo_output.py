from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_seo_output import SITE_URL, PageParser, check_pagination, check_pdf, local_file


def write_page(root, path, text):
    file = root / path.lstrip("/")
    if path.endswith("/"):
        file /= "index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, encoding="utf-8")


class SeoOutputTests(unittest.TestCase):
    def test_scholar_pdf_must_be_local_linked_and_under_page(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            pdf = root / "works" / "paper" / "paper.pdf"
            pdf.parent.mkdir(parents=True)
            pdf.write_bytes(b"%PDF-1.4\n")
            page = PageParser()
            page.feed('<meta name="citation_pdf_url" content="https://canererden.com/works/paper/paper.pdf">'
                      '<a href="/works/paper/paper.pdf">PDF</a>')
            self.assertEqual(check_pdf(root, page, SITE_URL + "/works/paper/"), [])
            page.meta["citation_pdf_url"] = [SITE_URL + "/assets/paper.pdf"]
            errors = check_pdf(root, page, SITE_URL + "/works/paper/")
            self.assertTrue(any("subdirectory" in error for error in errors))
            self.assertTrue(any("not linked" in error for error in errors))

    def test_extensionless_html_resolution(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            write_page(root, "/teaching/course.html", "course")
            self.assertEqual(
                local_file(root, SITE_URL + "/teaching/course"),
                root / "teaching" / "course.html",
            )

    def test_pagination_covers_all_records_without_duplicates(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            sitemap = set()
            urls = [f"{SITE_URL}/bibliography/paper-{number}/" for number in range(21)]
            for number, url in enumerate(urls):
                write_page(root, f"/bibliography/paper-{number}/", f'<link rel="canonical" href="{url}">')
            for prefix in ("/publications/", "/en/publications/"):
                for number in (1, 2):
                    path = prefix if number == 1 else f"{prefix}page/2/"
                    sitemap.add(SITE_URL + path)
                    other = f"{prefix}page/2/" if number == 1 else prefix
                    entries = urls[:20] if number == 1 else urls[20:]
                    titles = "".join(
                        f'<h2 class="publication-list__title"><a href="{url}">Title</a></h2>'
                        for url in entries
                    )
                    write_page(root, path, titles + f'<a href="{other}">Other page</a>')
            self.assertEqual(check_pagination(root, sitemap), [])
            write_page(root, "/publications/page/2/", (
                f'<h2 class="publication-list__title"><a href="{urls[0]}">Duplicate</a></h2>'
                '<a href="/publications/">Other page</a>'
            ))
            self.assertTrue(any("duplicates or omit" in error for error in check_pagination(root, sitemap)))


if __name__ == "__main__":
    unittest.main()
