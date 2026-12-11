import re
import unittest
from datetime import date

import crawl

LEGACY = ("index.html", "privacy.html", "support.html", "choices.html")


def locations(name):
    text = (crawl.ROOT / name).read_text(encoding="utf-8")
    return re.findall(r"<loc>([^<]+)</loc>", text), re.findall(r"<lastmod>([^<]+)</lastmod>", text), text


class Sitemaps(unittest.TestCase):
    def test_the_index_lists_one_plain_sitemap_per_language(self):
        children, _, text = locations("sitemap.xml")
        self.assertIn("<sitemapindex", text)
        self.assertEqual(children, [f"{crawl.BASE}/sitemap-{lang}.xml" for lang in crawl.LANGUAGES])
        for lang in crawl.LANGUAGES:
            self.assertNotIn("<sitemapindex", locations(f"sitemap-{lang}.xml")[2])

    def test_each_sitemap_is_exactly_the_indexable_pages_of_its_language(self):
        for lang in crawl.LANGUAGES:
            urls, _, _ = locations(f"sitemap-{lang}.xml")
            indexable = {crawl.absolute(url) for url, page in crawl.by_language(lang).items()
                         if "noindex" not in page.meta.get("robots", "")}
            self.assertEqual(len(urls), len(set(urls)), lang)
            self.assertEqual(set(urls), indexable, lang)
            self.assertTrue(urls, lang)

    def test_lastmod_is_a_past_day(self):
        today = date.today()
        for name in ["sitemap.xml"] + [f"sitemap-{lang}.xml" for lang in crawl.LANGUAGES]:
            urls, days, _ = locations(name)
            self.assertEqual(len(urls), len(days), name)
            for day in days:
                self.assertLessEqual(date.fromisoformat(day), today, name)

    def test_robots_names_the_sitemap_and_blocks_nothing(self):
        robots = (crawl.ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn(f"Sitemap: {crawl.BASE}/sitemap.xml", robots)
        self.assertNotIn("Disallow", robots)

    def test_the_footer_of_every_page_links_the_sitemap(self):
        for url, page in crawl.pages().items():
            self.assertIn(f"{crawl.BASE_PATH}/sitemap.xml", page.links, url)


class LegacyAddresses(unittest.TestCase):
    def test_old_addresses_relay_once_to_an_indexable_page(self):
        pages = crawl.pages()
        for name in LEGACY:
            relay = crawl.parse(crawl.ROOT / name)
            self.assertIn("noindex", relay.meta["robots"], name)
            self.assertIn(relay.refresh, pages, name)
            self.assertIsNone(pages[relay.refresh].refresh, name)
            self.assertEqual(relay.canonical, [crawl.absolute(relay.refresh)], name)
            self.assertIn(relay.refresh, relay.links, f"{name} has no visible link to its target")

    def test_the_404_page_is_not_indexable_and_links_every_home(self):
        page = crawl.parse(crawl.ROOT / "404.html")
        self.assertIn("noindex", page.meta["robots"])
        for lang in crawl.LANGUAGES:
            self.assertIn(f"{crawl.BASE_PATH}/{lang}/", page.links)


if __name__ == "__main__":
    unittest.main()
