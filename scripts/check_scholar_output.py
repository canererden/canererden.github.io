from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


SITE_DIR = Path("_site")
BIBLIOGRAPHY_DIR = SITE_DIR / "bibliography"
SITEMAP_PATH = SITE_DIR / "sitemap.xml"
SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


class PublicationPageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
        self.canonical = None
        self.abstract_depth = 0
        self.has_visible_abstract = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("name"):
            self.meta.setdefault(attrs["name"].lower(), []).append(
                attrs.get("content", "").strip()
            )
        elif tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.canonical = attrs.get("href")
        elif tag == "section" and "publication-record__abstract" in attrs.get("class", "").split():
            self.abstract_depth += 1

    def handle_endtag(self, tag):
        if tag == "section" and self.abstract_depth:
            self.abstract_depth -= 1

    def handle_data(self, data):
        if self.abstract_depth and data.strip():
            self.has_visible_abstract = True


def fail(message):
    print(f"Scholar output check failed: {message}", file=sys.stderr)
    raise SystemExit(1)


if not BIBLIOGRAPHY_DIR.is_dir():
    fail("generated bibliography directory is missing")
if not SITEMAP_PATH.is_file():
    fail("generated sitemap.xml is missing")

page_files = sorted(BIBLIOGRAPHY_DIR.rglob("index.html"))
if not page_files:
    fail("no generated publication detail pages found")

try:
    sitemap_root = ET.parse(SITEMAP_PATH).getroot()
except ET.ParseError as error:
    fail(f"sitemap.xml is not valid XML: {error}")

sitemap_urls = {
    node.text.strip()
    for node in sitemap_root.findall(f"{SITEMAP_NS}url/{SITEMAP_NS}loc")
    if node.text and node.text.strip()
}

for sitemap_url in sitemap_urls:
    site_path = unquote(urlsplit(sitemap_url).path).lstrip("/")
    html_path = SITE_DIR / site_path
    if site_path.endswith("/"):
        html_path = html_path / "index.html"
    if not html_path.is_file() or html_path.suffix.lower() not in {".htm", ".html"}:
        continue

    parser = PublicationPageParser()
    try:
        parser.feed(html_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as error:
        fail(f"cannot read sitemap page {html_path}: {error}")
    robots = ",".join(parser.meta.get("robots", [])).lower()
    if "noindex" in robots:
        fail(f"noindex page must not appear in sitemap: {sitemap_url}")

eligible_count = 0
for page_file in page_files:
    parser = PublicationPageParser()
    try:
        parser.feed(page_file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as error:
        fail(f"cannot read {page_file}: {error}")

    title = next(iter(parser.meta.get("citation_title", [])), "")
    year = next(iter(parser.meta.get("citation_publication_date", [])), "")
    authors = parser.meta.get("citation_author", [])
    description = next(iter(parser.meta.get("description", [])), "")
    robots = ",".join(parser.meta.get("robots", [])).lower()
    abstract_url = next(
        iter(parser.meta.get("citation_abstract_html_url", [])), ""
    )
    pdf_url = next(iter(parser.meta.get("citation_pdf_url", [])), "")
    noindex = "noindex" in robots
    eligible = bool(
        title and year and any(author.strip() for author in authors)
        and (parser.has_visible_abstract or pdf_url)
    )

    if not title or not parser.canonical:
        fail(f"{page_file} is missing a citation title or canonical URL")
    if not description:
        fail(f"{page_file} is missing a meta description")
    if not parser.has_visible_abstract and title.casefold() not in description.casefold():
        fail(f"{page_file} has no abstract and its description omits the title")
    if bool(abstract_url) != parser.has_visible_abstract:
        fail(f"{page_file} abstract metadata does not match visible abstract content")
    if abstract_url and abstract_url != parser.canonical:
        fail(f"{page_file} abstract URL differs from its canonical URL")
    if noindex == eligible:
        fail(f"{page_file} robots indexability does not match its bibliographic completeness")
    if eligible and parser.canonical not in sitemap_urls:
        fail(f"indexable publication is missing from sitemap: {parser.canonical}")
    if not eligible and parser.canonical in sitemap_urls:
        fail(f"noindex publication must not appear in sitemap: {parser.canonical}")

    eligible_count += int(eligible)

if not eligible_count:
    fail("no indexable publication pages were found")

print(
    f"Validated {len(page_files)} publication pages; "
    f"{eligible_count} indexable pages are in the sitemap."
)
