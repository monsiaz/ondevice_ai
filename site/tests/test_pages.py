import json
import re
import struct
import unittest

import crawl

FORBIDDEN = (
    "revolutionary", "seamless", "unleash", "game-chang", "cutting-edge", "supercharge", "effortless", "empower",
    "elevate", "delve", "robust", "leverage", "unlock", "harness", "next-level", "world-class", "state-of-the-art",
    "in today's", "look no further", "blazing",
    "révolutionnaire", "sans effort", "libérez", "incontournable", "booster", "à l'ère de", "plongeons",
    "nouvelle génération", "à la pointe",
)
HTML_LIMIT = 50_000
CSS_LIMIT = 14_000


class Markup(unittest.TestCase):
    def test_images_have_alt_and_dimensions(self):
        for url, page in crawl.pages().items():
            for image in page.images:
                for attribute in ("alt", "width", "height"):
                    self.assertIn(attribute, image, f"{url}: {image.get('src')}")

    def test_landmarks_and_skip_link(self):
        for url, page in crawl.pages().items():
            for needle in ('<main id="main">', "<header", "<footer", '<a class="skip" href="#main">'):
                self.assertIn(needle, page.source, url)

    def test_no_token_or_link_syntax_is_left_in_a_page(self):
        for url, page in crawl.pages().items():
            leftover = re.search(r"\{\{|\}\}|\(page:|\]\(|\*\*", page.visible + page.title + page.meta["description"])
            self.assertIsNone(leftover, url)


class StructuredData(unittest.TestCase):
    def graphs(self):
        for url, page in crawl.pages().items():
            self.assertEqual(len(page.json_ld), 1, url)
            yield url, page, json.loads(page.json_ld[0])["@graph"]

    def test_json_ld_parses_and_names_its_types(self):
        for url, _, graph in self.graphs():
            types = [node["@type"] for node in graph]
            depth = len(url[len(crawl.BASE_PATH):].strip("/").split("/"))
            self.assertIn("SoftwareApplication" if depth == 1 else "BreadcrumbList", types, url)

    def test_no_rating_without_ratings_on_the_app_store(self):
        release = json.loads((crawl.ROOT / "data" / "release.json").read_text(encoding="utf-8"))
        for url, _, graph in self.graphs():
            for node in graph:
                if "aggregateRating" in node:
                    self.assertGreater(release["ratingCount"], 0, url)
                    self.assertEqual(node["aggregateRating"]["ratingCount"], release["ratingCount"], url)

    def test_questions_and_list_items_are_visible_on_the_page(self):
        for url, page, graph in self.graphs():
            for node in graph:
                if node["@type"] == "FAQPage":
                    for entry in node["mainEntity"]:
                        self.assertIn(entry["name"], page.visible, url)
                if node["@type"] == "ItemList":
                    for item in node["itemListElement"]:
                        self.assertIn(item["url"][len(crawl.BASE) - len(crawl.BASE_PATH):], page.links, url)

    def test_breadcrumbs_end_on_the_page_itself(self):
        for url, _, graph in self.graphs():
            for node in graph:
                if node["@type"] == "BreadcrumbList":
                    self.assertEqual(node["itemListElement"][-1]["item"], crawl.absolute(url), url)


class Weight(unittest.TestCase):
    def test_html_and_css_stay_under_budget(self):
        for url, page in crawl.pages().items():
            self.assertLessEqual(len(page.source.encode("utf-8")), HTML_LIMIT, url)
        self.assertLessEqual((crawl.ROOT / "assets" / "site.css").stat().st_size, CSS_LIMIT)

    def test_nothing_is_loaded_from_another_host_and_no_script_runs(self):
        for url, page in crawl.pages().items():
            for resource in page.resources:
                self.assertTrue(resource.startswith(crawl.BASE_PATH + "/"), f"{url}: {resource}")
                self.assertTrue(crawl.internal_target(resource)[0].is_file(), f"{url}: {resource}")
            for script in page.scripts:
                self.assertEqual(script.get("type"), "application/ld+json", url)
        css = (crawl.ROOT / "assets" / "site.css").read_text(encoding="utf-8")
        self.assertNotRegex(css, r"@import|url\(")

    def test_open_graph_images_exist_at_1200_by_630(self):
        for url, page in crawl.pages().items():
            image = page.meta["og:image"]
            self.assertTrue(image.startswith(crawl.BASE + "/assets/"), url)
            data = (crawl.ROOT / image[len(crawl.BASE) + 1:]).read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n", image)
            self.assertEqual(struct.unpack(">II", data[16:24]), (1200, 630), image)


class Copy(unittest.TestCase):
    def test_no_forbidden_word(self):
        for url, page in crawl.pages().items():
            text = page.visible.lower() + page.title.lower() + page.meta["description"].lower()
            for word in FORBIDDEN:
                self.assertNotIn(word, text, f"{url}: {word!r}")

    def test_no_em_dash_anywhere(self):
        for url, page in crawl.pages().items():
            self.assertNotIn("—", page.source, url)

    def test_french_pages_have_no_en_dash_aside(self):
        for url, page in crawl.by_language("fr").items():
            self.assertNotIn(" – ", page.visible, url)


if __name__ == "__main__":
    unittest.main()
