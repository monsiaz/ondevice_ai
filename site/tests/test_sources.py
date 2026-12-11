"""Checks on what the site is built from: content files, strings, catalog rules."""
import json
import re
import sys
import unittest

import crawl

sys.path.insert(0, str(crawl.ROOT / "site"))

from gen import catalog as catalog_module  # noqa: E402
from gen import markdown  # noqa: E402
from gen.locale import Locale  # noqa: E402

FIGURE = re.compile(r"\d+(?:[.,]\d+)?\s?(GB|MB|Go|Mo|tokens/s|tokens per second|jetons/s|jetons par seconde)\b|\b\d+\s?/\s?30\b|\b\d+ (of|sur) 30\b")


class Sources(unittest.TestCase):
    def test_both_languages_have_the_same_strings_and_placeholders(self):
        english = crawl.strings("en")
        for lang in crawl.LANGUAGES:
            other = crawl.strings(lang)
            self.assertEqual(set(english), set(other), lang)
            for key, value in english.items():
                if isinstance(value, str):
                    self.assertEqual(sorted(re.findall(r"\{(\w+)\}", value)), sorted(re.findall(r"\{(\w+)\}", other[key])), f"{lang} {key}")

    def test_both_languages_have_the_same_written_pages(self):
        folders = {lang: {p.relative_to(crawl.ROOT / "site" / "content" / lang).as_posix()
                          for p in (crawl.ROOT / "site" / "content" / lang).rglob("*.md")} for lang in crawl.LANGUAGES}
        for lang in crawl.LANGUAGES:
            self.assertEqual(folders[lang], folders["en"], lang)

    def test_no_catalog_figure_is_typed_in_strings(self):
        for lang in crawl.LANGUAGES:
            for key, value in crawl.strings(lang).items():
                if isinstance(value, str):
                    self.assertIsNone(FIGURE.search(value), f"{lang} {key}")

    def test_no_catalog_figure_is_typed_in_content_outside_comparisons(self):
        content = crawl.ROOT / "site" / "content"
        for path in content.rglob("*.md"):
            if path.parent.name == "compare":
                continue
            for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), start=1):
                self.assertIsNone(FIGURE.search(line), f"{path.relative_to(content)}:{number}: {line[:80]}")


class CatalogRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = catalog_module.load()

    def test_estimates_reproduce_the_figures_of_the_data_notes(self):
        qwen = self.catalog.by_slug["qwen3-1-7b"]
        self.assertAlmostEqual(self.catalog.estimate("A20 Pro", qwen), 95.6, delta=0.1)
        self.assertAlmostEqual(self.catalog.estimate("A19 Pro", self.catalog.by_slug["qwen3-5-2b"]), 60.0, delta=0.1)

    def test_no_estimate_outside_the_fitted_range_or_without_a_line(self):
        smallest = self.catalog.by_slug["lfm2-350m"]
        self.assertIsNone(self.catalog.estimate("A20 Pro", smallest))
        self.assertIsNone(self.catalog.estimate("A19", self.catalog.by_slug["qwen3-1-7b"]))

    def test_a_model_fits_when_the_nominal_memory_covers_its_requirement(self):
        four_gib = {"minimumMemoryBytes": 4 * 2**30}
        self.assertFalse(catalog_module.fits(four_gib, 4))
        self.assertTrue(catalog_module.fits(four_gib, 6))

    def test_live_models_are_those_of_the_live_version(self):
        live = {model["id"] for model in self.catalog.live_models}
        self.assertEqual(live, set(self.catalog.version(self.catalog.live_version)["models"]))
        self.assertLess(len(live), len(self.catalog.models))

    def test_every_device_range_has_devices_and_every_model_a_summary(self):
        for group in self.catalog.groups:
            self.assertTrue(group["devices"], group["slug"])
        for model in self.catalog.models:
            self.assertEqual(set(self.catalog.summaries[model["summaryKey"]]), set(crawl.LANGUAGES), model["name"])

    def test_slugs(self):
        self.assertEqual(catalog_module.slugify("Qwen3.5 0.8B"), "qwen3-5-0-8b")
        self.assertEqual(catalog_module.slugify("Gemma 3n E2B"), "gemma-3n-e2b")


class Formats(unittest.TestCase):
    def test_sizes_follow_the_language(self):
        self.assertEqual(Locale("en").size(1_824_807_894), "1.82 GB")
        self.assertEqual(Locale("fr").size(1_824_807_894), "1,82 Go")
        self.assertEqual(Locale("fr").size(712_575_975), "713 Mo")
        self.assertEqual(Locale("en").gibibytes(1_610_612_736), "1.5 GB")
        self.assertEqual(Locale("fr").tokens(131072), "131 072 jetons")
        self.assertEqual(Locale("fr").day("2026-12-11"), "11 décembre 2026")


class Markdown(unittest.TestCase):
    def render(self, source):
        return markdown.render(source, lambda target: "/x/" if target.startswith("page:") else target)

    def test_blocks(self):
        html, questions = self.render("## Title\n\nText with **bold** and [a link](page:home).\n\n- one\n- two\n\n?? Why?\nBecause & so.")
        self.assertIn('<h2 id="title">Title</h2>', html)
        self.assertIn('<strong>bold</strong> and <a href="/x/">a link</a>', html)
        self.assertIn("<ul><li>one</li><li>two</li></ul>", html)
        self.assertEqual(questions, [("Why?", "Because & so.")])
        self.assertIn("Because &amp; so.", html)

    def test_table_and_note(self):
        html, _ = self.render("| A | B |\n|---|---|\n| 1 | 2 |\n\n> Read today.")
        self.assertIn('<th scope="col">A</th>', html)
        self.assertIn('<th scope="row">1</th><td>2</td>', html)
        self.assertIn('<p class="note">Read today.</p>', html)

    def test_heading_ids_are_unique(self):
        html, _ = self.render("## Same\n\n## Same")
        self.assertIn('id="same"', html)
        self.assertIn('id="same-2"', html)


if __name__ == "__main__":
    unittest.main()
