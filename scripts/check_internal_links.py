from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit


SITE_DIR = Path("_site")
SITE_URL = "https://canererden.com/"
SITE_HOSTS = {"canererden.com", "www.canererden.com", "canererden.github.io"}
# This book is published by a separate GitHub Pages project.
SEPARATE_PROJECT_PATHS = ("/veri-analizi-python/",)


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.anchors.add(attrs["id"])
        if tag == "a":
            if attrs.get("name"):
                self.anchors.add(attrs["name"])
            if attrs.get("href"):
                self.links.append(attrs["href"])


def parse_page(path):
    parser = PageLinks()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def check_links(site_dir):
    site_dir = site_dir.resolve()
    pages = {path: parse_page(path) for path in site_dir.rglob("*.html")}
    if not pages:
        raise ValueError(f"No generated HTML pages found in {site_dir}")

    failures = []
    for source, page in pages.items():
        relative = source.relative_to(site_dir).as_posix()
        page_url = urljoin(SITE_URL, relative)
        for href in page.links:
            target = urlsplit(urljoin(page_url, href))
            if target.scheme not in {"http", "https"} or target.hostname not in SITE_HOSTS:
                continue
            if any(target.path.startswith(prefix) for prefix in SEPARATE_PROJECT_PATHS):
                continue
            path = unquote(target.path).lstrip("/")
            destination = (site_dir / path).resolve()
            if not destination.is_relative_to(site_dir):
                failures.append(f"{relative}: {href} escapes the site directory")
                continue
            if destination.is_dir():
                destination = destination / "index.html"
            elif not destination.is_file() and not destination.suffix:
                destination = destination.with_suffix(".html")
            if not destination.is_file():
                failures.append(f"{relative}: {href} has no generated target")
                continue
            fragment = unquote(target.fragment)
            if fragment and not fragment.startswith(":~:text=") and destination in pages:
                if fragment not in pages[destination].anchors:
                    failures.append(f"{relative}: {href} has no matching anchor")
    return len(pages), failures


def main():
    try:
        count, failures = check_links(SITE_DIR)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Internal link check failed: {error}", file=sys.stderr)
        return 1
    if failures:
        for failure in failures:
            print(failure, file=sys.stderr)
        print(f"Internal link check failed: {len(failures)} broken links", file=sys.stderr)
        return 1
    print(f"Validated internal links in {count} generated HTML pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
