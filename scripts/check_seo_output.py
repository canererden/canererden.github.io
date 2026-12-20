from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET


SITE_URL = "https://canererden.com"
PER_PAGE = 20


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.in_title = False
        self.lang = ""
        self.meta = {}
        self.canonicals = []
        self.alternates = {}
        self.links = []
        self.publications = []
        self.in_publication_title = False
        self.in_json = False
        self.json_text = ""
        self.json_errors = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang", "")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta" and attrs.get("name"):
            self.meta.setdefault(attrs["name"].lower(), []).append(
                attrs.get("content", "").strip()
            )
        elif tag == "link":
            rel = attrs.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonicals.append(attrs.get("href", ""))
            if "alternate" in rel and attrs.get("hreflang"):
                self.alternates.setdefault(attrs["hreflang"].lower(), []).append(
                    attrs.get("href", "")
                )
        elif tag == "h2" and "publication-list__title" in attrs.get("class", "").split():
            self.in_publication_title = True
        elif tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
            if self.in_publication_title:
                self.publications.append(attrs["href"])
        elif tag == "script" and attrs.get("type") == "application/ld+json":
            self.in_json = True
            self.json_text = ""

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h2":
            self.in_publication_title = False
        elif tag == "script" and self.in_json:
            try:
                json.loads(self.json_text)
            except json.JSONDecodeError as error:
                self.json_errors.append(str(error))
            self.in_json = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_json:
            self.json_text += data


def local_file(root, url):
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.netloc != urlsplit(SITE_URL).netloc:
        return None
    path = unquote(parts.path).lstrip("/")
    if ".." in Path(path).parts:
        return None
    result = root / path
    if parts.path.endswith("/"):
        result /= "index.html"
    elif not result.is_file() and not Path(path).suffix:
        result = result.with_suffix(".html")
    return result


def read_page(path):
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def check_pdf(root, page, canonical):
    errors = []
    for pdf in page.meta.get("citation_pdf_url", []):
        page_url = urlsplit(canonical)
        pdf_url = urlsplit(pdf)
        page_dir = page_url.path if page_url.path.endswith("/") else page_url.path.rsplit("/", 1)[0] + "/"
        target = local_file(root, pdf)
        if (
            pdf_url.scheme != page_url.scheme
            or pdf_url.netloc != page_url.netloc
            or not unquote(pdf_url.path).startswith(unquote(page_dir))
            or not pdf_url.path.lower().endswith(".pdf")
            or pdf_url.query
            or pdf_url.fragment
            or target is None
        ):
            errors.append(f"{canonical}: Scholar PDF must be in the page's subdirectory: {pdf}")
        elif not target.is_file() or target.stat().st_size > 5_000_000 or target.read_bytes()[:5] != b"%PDF-":
            errors.append(f"{canonical}: Scholar PDF is missing, invalid, or exceeds 5 MB: {pdf}")
        if pdf not in {urljoin(canonical, href) for href in page.links}:
            errors.append(f"{canonical}: Scholar PDF is not linked on the page: {pdf}")
    return errors


def check_pagination(root, sitemap_urls):
    errors = []
    expected = set()
    for path in (root / "bibliography").rglob("index.html"):
        page = read_page(path)
        if len(page.canonicals) != 1:
            errors.append(f"{path}: expected one canonical URL")
        else:
            expected.add(page.canonicals[0])
    if not expected:
        return ["No publication detail pages found"]

    total_pages = (len(expected) + PER_PAGE - 1) // PER_PAGE
    language_lists = []
    for prefix in ("/publications/", "/en/publications/"):
        seen = []
        for number in range(1, total_pages + 1):
            path = prefix if number == 1 else f"{prefix}page/{number}/"
            url = SITE_URL + path
            file = local_file(root, url)
            if file is None or not file.is_file():
                errors.append(f"Missing publication page: {url}")
                continue
            if url not in sitemap_urls:
                errors.append(f"Publication page missing from sitemap: {url}")
            page = read_page(file)
            links = [urljoin(url, href) for href in page.publications]
            remaining = len(expected) - (number - 1) * PER_PAGE
            if len(links) != min(PER_PAGE, remaining):
                errors.append(f"{url}: expected {min(PER_PAGE, remaining)} publications, got {len(links)}")
            seen.extend(links)
            for other in range(1, total_pages + 1):
                if other == number:
                    continue
                other_path = prefix if other == 1 else f"{prefix}page/{other}/"
                if SITE_URL + other_path not in {urljoin(url, href) for href in page.links}:
                    errors.append(f"{url}: missing link to {other_path}")
        if len(seen) != len(set(seen)) or set(seen) != expected:
            errors.append(f"{prefix}: publication pages contain duplicates or omit details")
        language_lists.append(seen)
    if language_lists[0] != language_lists[1]:
        errors.append("Turkish and English publication ordering differs")
    return errors


def check_site(root):
    errors = []
    sitemap = root / "sitemap.xml"
    if not sitemap.is_file():
        return ["sitemap.xml is missing"]
    try:
        sitemap_root = ET.parse(sitemap).getroot()
    except ET.ParseError as error:
        return [f"Invalid sitemap.xml: {error}"]
    urls = [
        node.text.strip()
        for node in sitemap_root.findall("{*}url/{*}loc")
        if node.text and node.text.strip()
    ]
    if not urls or len(urls) != len(set(urls)):
        errors.append("Sitemap is empty or contains duplicate URLs")
    sitemap_urls = set(urls)
    pages = {}
    for url in urls:
        file = local_file(root, url)
        if file is None or not file.is_file():
            errors.append(f"Sitemap URL has no local output: {url}")
            continue
        if file.suffix.lower() not in {".htm", ".html"}:
            continue
        page = read_page(file)
        pages[url] = page
        if not page.title.strip() or not page.meta.get("description", [""])[0] or not page.lang:
            errors.append(f"{url}: missing title, description, or HTML language")
        if page.canonicals != [url]:
            errors.append(f"{url}: canonical does not match sitemap URL: {page.canonicals}")
        if "noindex" in ",".join(page.meta.get("robots", [])).lower():
            errors.append(f"{url}: noindex page appears in sitemap")
        errors.extend(f"{url}: invalid JSON-LD: {error}" for error in page.json_errors)
        errors.extend(check_pdf(root, page, url))
    for url, page in pages.items():
        if not page.alternates:
            continue
        if any(len(values) != 1 for values in page.alternates.values()):
            errors.append(f"{url}: duplicate hreflang values")
            continue
        alternates = {lang: values[0] for lang, values in page.alternates.items()}
        if url not in alternates.values():
            errors.append(f"{url}: hreflang does not include itself")
        for target in set(alternates.values()):
            if target not in pages:
                errors.append(f"{url}: hreflang target is absent from sitemap: {target}")
            elif pages[target].alternates != page.alternates:
                errors.append(f"{url}: hreflang is not reciprocal with {target}")
    errors.extend(check_pagination(root, sitemap_urls))
    return errors


if __name__ == "__main__":
    site_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("_site")
    errors = check_site(site_dir)
    if errors:
        for error in errors:
            print(f"SEO output check failed: {error}", file=sys.stderr)
        raise SystemExit(1)
    print("Validated sitemap, canonical URLs, hreflang, JSON-LD, Scholar PDFs and publication pagination.")
