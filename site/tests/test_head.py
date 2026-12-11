import re
import unittest

import crawl


def normal(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower().replace("| ondeviceai", "")).strip()


class Canonical(unittest.TestCase):
    def test_every_page_has_one_canonical_equal_to_its_own_absolute_address(self):
        for url, page in crawl.pages().items():
            self.assertEqual(page.canonical, [crawl.absolute(url)], url)
            self.assertTrue(page.canonical[0].startswith(crawl.BASE + "/"), url)


class Hreflang(unittest.TestCase):
    def test_a_page_cites_itself_under_its_own_language(self):
        for url, page in crawl.pages().items():
            self.assertEqual(page.alternates.get(page.lang), crawl.absolute(url), url)

    def test_alternates_are_reciprocal_and_point_to_built_pages(self):
        pages = crawl.pages()
        by_absolute = {crawl.absolute(url): page for url, page in pages.items()}
        for url, page in pages.items():
            for code, target in page.alternates.items():
                self.assertIn(target, by_absolute, f"{url} -> {target}")
                if code == "x-default":
                    continue
                self.assertIn(code, crawl.LANGUAGES, url)
                other = by_absolute[target]
                self.assertEqual(other.lang, code, url)
                self.assertEqual(other.alternates.get(page.lang), crawl.absolute(url), f"{target} does not cite {url}")

    def test_x_default_is_the_english_version(self):
        default = crawl.CONFIG["defaultLanguage"]
        for url, page in crawl.pages().items():
            self.assertEqual(page.alternates.get("x-default"), page.alternates.get(default), url)
            self.assertIn("x-default", page.alternates, url)

    def test_every_page_has_both_languages(self):
        for url, page in crawl.pages().items():
            self.assertEqual(set(page.alternates), set(crawl.LANGUAGES) | {"x-default"}, url)

    def test_html_lang_matches_the_folder(self):
        for url, page in crawl.pages().items():
            self.assertEqual(page.lang, url[len(crawl.BASE_PATH) + 1:].split("/")[0], url)


class Uniqueness(unittest.TestCase):
    def assert_unique(self, value_of, name):
        seen = {}
        for url, page in crawl.pages().items():
            value = value_of(page)
            self.assertTrue(value, f"{url} has no {name}")
            self.assertNotIn(value, seen, f"{name} shared by {url} and {seen.get(value)}")
            seen[value] = url

    def test_titles_are_unique(self):
        self.assert_unique(lambda page: page.title, "title")

    def test_descriptions_are_unique(self):
        self.assert_unique(lambda page: page.meta.get("description"), "description")

    def test_h1_are_unique_and_there_is_exactly_one(self):
        for url, page in crawl.pages().items():
            self.assertEqual(len(page.h1), 1, url)
        self.assert_unique(lambda page: page.h1[0], "h1")

    def test_h1_differs_from_title(self):
        for url, page in crawl.pages().items():
            self.assertNotEqual(normal(page.title), normal(page.h1[0]), url)

    def test_lengths(self):
        for url, page in crawl.pages().items():
            self.assertTrue(30 <= len(page.title) <= 65, f"{url}: title has {len(page.title)} characters")
            length = len(page.meta["description"])
            self.assertTrue(110 <= length <= 165, f"{url}: description has {length} characters")

    def test_open_graph_matches_the_page(self):
        for url, page in crawl.pages().items():
            self.assertEqual(page.meta["og:url"], crawl.absolute(url), url)
            self.assertEqual(page.meta["og:title"], page.title, url)
            self.assertEqual(page.meta["twitter:card"], "summary_large_image", url)


if __name__ == "__main__":
    unittest.main()
