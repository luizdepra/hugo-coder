"""Build a multilingual site and check which links the header marks current.

Requires Hugo extended and Dart Sass on PATH:
    python3 tests/test_navigation.py
"""
from html.parser import HTMLParser
from pathlib import Path
import os
import subprocess
import tempfile
import unittest


class Navigation(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.in_nav = False
        self.item = None
        self.links = {}
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if tag == "nav" and "navigation" in classes:
            self.in_nav = True
        elif self.in_nav and tag == "li" and "navigation-item" in classes:
            self.item = classes
        elif self.in_nav and self.item is not None and tag == "a" and "navigation-link" in classes:
            self.links[attrs["href"]] = (self.item, attrs.get("aria-current"))

    def handle_endtag(self, tag):
        if tag == "li":
            self.item = None
        elif tag == "nav":
            self.in_nav = False


class NavigationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.site = Path(temp.name)
        (cls.site / "themes").mkdir()
        theme = Path(__file__).resolve().parents[1]
        (cls.site / "themes" / "hugo-coder").symlink_to(theme, target_is_directory=True)
        (cls.site / "hugo.toml").write_text(
            '''
baseURL = "https://example.org/subsite/"
theme = "hugo-coder"
title = "Test"
defaultContentLanguage = "en"
[languages.en]
[languages.pt-br]
[[languages.en.menu.main]]
name = "Home"
url = "/"
[[languages.en.menu.main]]
name = "Blog"
url = "posts/"
[[languages.en.menu.main]]
name = "About"
url = "about/"
[[languages.en.menu.main]]
name = "External"
url = "https://example.net/subsite/posts/"
[[languages.en.menu.main]]
name = "Anchor"
url = "posts/#top"
[[languages.en.menu.main]]
name = "Page reference"
pageRef = "/reference"
[[languages.pt-br.menu.main]]
name = "Blog"
url = "posts/"
[[languages.pt-br.menu.main]]
name = "About"
url = "about/"
'''
        )
        for file in (
            "about.md", "about.pt-br.md", "reference.md", "posts/_index.md",
            "posts/_index.pt-br.md", "posts/example.md", "posts/example.pt-br.md",
            "posts-extra/example.md",
        ):
            path = cls.site / "content" / file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('+++\ntitle = "Test page"\n+++\nExample\n')
        subprocess.run(
            [os.environ.get("HUGO_BIN", "hugo"), "--noBuildLock", "--cacheDir",
             str(cls.site / "cache")],
            cwd=cls.site,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )

    def links(self, path):
        html = (self.site / "public" / path / "index.html").read_text()
        return Navigation(html).links

    def current(self, path, href, status):
        classes, aria = self.links(path)[href]
        self.assertIn(status, classes)
        self.assertEqual("page" if status == "active" else "true", aria)

    def not_current(self, path, href):
        classes, aria = self.links(path)[href]
        self.assertNotIn("active", classes)
        self.assertNotIn("ancestor", classes)
        self.assertIsNone(aria)

    def test_url_menu_matches_page_and_ancestors(self):
        self.current("", "/subsite/", "active")
        self.current("about", "/subsite/about/", "active")
        self.current("posts", "/subsite/posts/", "active")
        self.current("posts/example", "/subsite/posts/", "ancestor")
        self.not_current("posts-extra/example", "/subsite/posts/")
        self.not_current("posts/example", "/subsite/about/")
        self.not_current("posts/example", "/subsite/")
        self.not_current("posts/example", "https://example.net/subsite/posts/")
        self.not_current("posts/example", "/subsite/posts/#top")

    def test_language_and_page_reference(self):
        self.current("pt-br/posts", "/subsite/pt-br/posts/", "active")
        self.current("pt-br/posts/example", "/subsite/pt-br/posts/", "ancestor")
        self.not_current("pt-br/posts/example", "/subsite/pt-br/about/")
        self.current("reference", "/subsite/reference/", "active")


if __name__ == "__main__":
    unittest.main()
