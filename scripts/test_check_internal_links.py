from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_internal_links import check_links


class InternalLinkTests(unittest.TestCase):
    def test_internal_pages_and_fragments(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "nested").mkdir()
            (root / "index.html").write_text(
                '<a href="/nested/#caf%C3%A9">ok</a>'
                '<a href="/article#section">extensionless</a>'
                '<a href="/missing/">missing</a>'
                '<a href="/nested/#missing">missing anchor</a>'
                '<a href="/veri-analizi-python/intro.html">separate project</a>'
                '<a href="https://example.com/unavailable">external</a>',
                encoding="utf-8",
            )
            (root / "nested" / "index.html").write_text(
                '<h2 id="café">Title</h2>', encoding="utf-8"
            )
            (root / "article.html").write_text(
                '<h2 id="section">Title</h2>', encoding="utf-8"
            )
            count, errors = check_links(root)
            self.assertEqual(count, 3)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("no generated target" in error for error in errors))
            self.assertTrue(any("no matching anchor" in error for error in errors))

    def test_empty_site_fails(self):
        with TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                check_links(Path(temp))


if __name__ == "__main__":
    unittest.main()
