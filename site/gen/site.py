"""The set of pages of every language, their addresses and the links between them."""
import json
from html import escape
from urllib.parse import urlparse

from . import catalog as catalog_module
from . import content as content_module
from .locale import Locale

SITE = catalog_module.SITE
ROOT = catalog_module.ROOT
CONTENT_SECTIONS = ("features", "guides", "compare")
TOP_CONTENT = ("glossary", "support", "privacy", "your-choices", "terms")


class Site:
    def __init__(self):
        self.config = json.loads((SITE / "config.json").read_text(encoding="utf-8"))
        self.base = self.config["base"].rstrip("/")
        self.base_path = urlparse(self.base).path.rstrip("/")
        self.catalog = catalog_module.load()
        self.screenshots = json.loads((ROOT / "data" / "screenshots.json").read_text(encoding="utf-8"))["screenshots"]
        self.languages = [language["code"] for language in self.config["languages"]]
        self.default_language = self.config["defaultLanguage"]
        self.locales = {code: Locale(code) for code in self.languages}
        self.content = {code: content_module.load(code) for code in self.languages}
        self.pages = {code: {} for code in self.languages}

    def add(self, page):
        page["path"] = self.path_of(page["lang"], page["id"])
        self.pages[page["lang"]][page["id"]] = page

    def path_of(self, lang, page_id):
        sections = self.locales[lang].strings["sections"]
        written = self.content[lang].get(page_id)
        if page_id == "home":
            return f"/{lang}/"
        if page_id in sections:
            return f"/{lang}/{sections[page_id]}/"
        if page_id in TOP_CONTENT:
            return f"/{lang}/{written['slug']}/"
        section, name = page_id.split("/")
        if section in CONTENT_SECTIONS:
            name = written["slug"]
        elif name.startswith("family-"):
            name = name[len("family-"):]
        return f"/{lang}/{sections[section]}/{name}/"

    def href(self, lang, page_id, anchor=""):
        page = self.pages[lang].get(page_id)
        if page is None:
            raise KeyError(f"no page {page_id!r} in {lang}")
        return f"{self.base_path}{page['path']}{anchor}"

    def absolute(self, path):
        return f"{self.base}{path}"

    def asset(self, name):
        return f"{self.base_path}/assets/{name}"

    def link(self, lang, page_id, label=None):
        page = self.pages[lang][page_id]
        return f'<a href="{self.href(lang, page_id)}">{escape(label or page["label"], quote=False)}</a>'

    def resolve(self, lang):
        def resolve_link(target):
            if target.startswith("page:"):
                page_id, hash_sign, anchor = target[len("page:"):].partition("#")
                return self.href(lang, page_id, hash_sign + anchor)
            return target

        return resolve_link

    def alternates(self, page_id):
        return [(code, self.pages[code][page_id]) for code in self.languages if page_id in self.pages[code]]

    def indexable(self, lang):
        return [page for page in self.pages[lang].values() if not page.get("noindex")]
