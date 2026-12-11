"""Reads the built site from the repository root, the way a crawler would: files only, no generator code."""
import json
import re
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent.parent
CONFIG = json.loads((ROOT / "site" / "config.json").read_text(encoding="utf-8"))
BASE = CONFIG["base"].rstrip("/")
BASE_PATH = urlparse(BASE).path.rstrip("/")
LANGUAGES = [language["code"] for language in CONFIG["languages"]]
VOID = {"meta", "link", "img", "br", "hr", "input"}


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.h1 = []
        self.meta = {}
        self.canonical = []
        self.alternates = {}
        self.links = []
        self.ids = set()
        self.images = []
        self.scripts = []
        self.json_ld = []
        self.resources = []
        self.refresh = None
        self.text = []
        self.main_links = []
        self._stack = []
        self._capture = None

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag not in VOID:
            self._stack.append(tag)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "html":
            self.lang = attrs.get("lang")
        elif tag in ("title", "h1"):
            self._capture = [tag, ""]
        elif tag == "meta":
            name = attrs.get("name") or attrs.get("property") or attrs.get("http-equiv")
            if name:
                self.meta[name] = attrs.get("content", "")
            if attrs.get("http-equiv") == "refresh":
                self.refresh = attrs.get("content", "").split("url=")[-1]
        elif tag == "link":
            rel = attrs.get("rel")
            if rel == "canonical":
                self.canonical.append(attrs["href"])
            elif rel == "alternate" and "hreflang" in attrs:
                self.alternates[attrs["hreflang"]] = attrs["href"]
            else:
                self.resources.append(attrs.get("href", ""))
        elif tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
            if "main" in self._stack:
                self.main_links.append(attrs["href"])
        elif tag == "img":
            self.images.append(attrs)
            self.resources.append(attrs.get("src", ""))
        elif tag == "script":
            self.scripts.append(attrs)
            if attrs.get("src"):
                self.resources.append(attrs["src"])
            if attrs.get("type") == "application/ld+json":
                self._capture = ["json", ""]

    def handle_endtag(self, tag):
        if self._stack and self._stack[-1] == tag:
            self._stack.pop()
        if self._capture and tag in ("title", "h1", "script"):
            kind, text = self._capture
            if kind == "title":
                self.title = text.strip()
            elif kind == "h1":
                self.h1.append(re.sub(r"\s+", " ", text).strip())
            else:
                self.json_ld.append(text)
            self._capture = None

    def handle_data(self, data):
        if self._capture:
            self._capture[1] += data
        if "body" in self._stack and "script" not in self._stack:
            self.text.append(data)

    @property
    def visible(self):
        return re.sub(r"\s+", " ", " ".join(self.text))


def strings(lang):
    return json.loads((ROOT / "site" / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))


def parse(path):
    document = Document()
    document.source = path.read_text(encoding="utf-8")
    document.feed(document.source)
    return document


@lru_cache(maxsize=None)
def pages():
    """URL path (with the base path) -> parsed page, for every page under a language folder."""
    found = {}
    for lang in LANGUAGES:
        for path in sorted((ROOT / lang).rglob("index.html")):
            relative = path.parent.relative_to(ROOT).as_posix()
            found[f"{BASE_PATH}/{relative}/"] = parse(path)
    return found


def by_language(lang):
    prefix = f"{BASE_PATH}/{lang}/"
    return {url: page for url, page in pages().items() if url.startswith(prefix)}


def absolute(url_path):
    return BASE[: len(BASE) - len(BASE_PATH)] + url_path


def internal_target(href):
    """The file a root-relative link points to, and its anchor."""
    path, _, anchor = href.partition("#")
    relative = path[len(BASE_PATH):].lstrip("/")
    target = ROOT / relative
    if path.endswith("/"):
        target = target / "index.html"
    return target, anchor


def link_graph(lang):
    """Page -> pages of the same language it links to, one entry per link: two links to a page count twice."""
    urls = by_language(lang)
    return {url: [href.split("#")[0] for href in page.links if href.split("#")[0] in urls and href.split("#")[0] != url]
            for url, page in urls.items()}


def depths(lang):
    graph = link_graph(lang)
    home = f"{BASE_PATH}/{lang}/"
    seen, frontier = {home: 0}, [home]
    while frontier:
        following = []
        for url in frontier:
            for target in graph[url]:
                if target not in seen:
                    seen[target] = seen[url] + 1
                    following.append(target)
        frontier = following
    return seen


def pagerank(lang, damping=0.85, rounds=50):
    graph = link_graph(lang)
    count = len(graph)
    rank = {url: 1 / count for url in graph}
    for _ in range(rounds):
        following = {url: (1 - damping) / count for url in graph}
        for url, targets in graph.items():
            if not targets:
                for other in graph:
                    following[other] += damping * rank[url] / count
            for target in targets:
                following[target] += damping * rank[url] / len(targets)
        rank = following
    return rank
