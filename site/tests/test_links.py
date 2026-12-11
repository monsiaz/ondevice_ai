import unittest

import crawl

HUBS = ("features", "models", "guides")
LEGAL = ("your-choices", "terms", "licenses", "vos-choix", "conditions", "licences")


def segments(url):
    return url[len(crawl.BASE_PATH):].strip("/").split("/")


class Links(unittest.TestCase):
    def test_internal_links_point_to_existing_files_and_anchors(self):
        for url, page in crawl.pages().items():
            for href in page.links:
                if not href.startswith("/"):
                    continue
                self.assertTrue(href.startswith(crawl.BASE_PATH + "/"), f"{url}: {href} is outside the base path")
                target, anchor = crawl.internal_target(href)
                self.assertTrue(target.is_file(), f"{url}: {href} leads to no file")
                if anchor:
                    self.assertIn(anchor, crawl.parse(target).ids, f"{url}: {href} has no such anchor")

    def test_page_links_end_with_a_slash_and_never_reach_a_relay(self):
        for url, page in crawl.pages().items():
            for href in page.links:
                path = href.split("#")[0]
                if path.startswith("/") and not path.endswith(".xml"):
                    self.assertTrue(path.endswith("/"), f"{url}: {href}")

    def test_no_empty_or_relative_link(self):
        for url, page in crawl.pages().items():
            for href in page.links:
                self.assertTrue(href.startswith(("/", "https://", "#main")), f"{url}: {href!r}")

    def test_slugs_are_lowercase_ascii(self):
        for url in crawl.pages():
            for segment in segments(url):
                self.assertRegex(segment, r"^[a-z0-9]+(-[a-z0-9]+)*$", url)


class Reach(unittest.TestCase):
    def test_every_page_is_within_three_clicks_of_its_home(self):
        for lang in crawl.LANGUAGES:
            depth = crawl.depths(lang)
            for url in crawl.by_language(lang):
                self.assertIn(url, depth, f"{url} cannot be reached from the home page")
                self.assertLessEqual(depth[url], 3, url)

    def test_every_page_has_two_links_from_the_body_of_other_pages(self):
        for lang in crawl.LANGUAGES:
            pages = crawl.by_language(lang)
            incoming = {url: set() for url in pages}
            for url, page in pages.items():
                for href in page.main_links:
                    target = href.split("#")[0]
                    if target in incoming and target != url:
                        incoming[target].add(url)
            for url, sources in incoming.items():
                if len(segments(url)) == 1:
                    continue
                self.assertGreaterEqual(len(sources), 2, f"{url} has {len(sources)} links from page bodies")


class PageRank(unittest.TestCase):
    def test_hubs_outrank_legal_pages_and_every_page_outside_the_navigation(self):
        """Privacy is left out of the comparison: guides and features cite it on purpose."""
        for lang in crawl.LANGUAGES:
            rank = crawl.pagerank(lang)
            ordered = sorted(rank, key=rank.get, reverse=True)
            print(f"\nInternal PageRank, {lang} ({len(ordered)} pages)")
            for url in ordered[:8]:
                print(f"  top    {rank[url]:.4f}  {url}")
            for url in ordered[-8:]:
                print(f"  bottom {rank[url]:.4f}  {url}")
            sections = crawl.strings(lang)["sections"]
            hub_slugs = [sections[name] for name in HUBS]
            hubs = [url for url in ordered if len(segments(url)) == 2 and segments(url)[1] in hub_slugs]
            self.assertEqual(len(hubs), len(HUBS), lang)
            legal = [url for url in ordered if len(segments(url)) == 2 and segments(url)[1] in LEGAL]
            self.assertEqual(len(legal), 3, lang)
            deep = [url for url in ordered if len(segments(url)) == 3 and segments(url)[2] not in ("iphone", "ipad")]
            for hub in hubs:
                for page in legal + deep:
                    self.assertGreater(rank[hub], rank[page], f"{page} outranks {hub}")


if __name__ == "__main__":
    unittest.main()
