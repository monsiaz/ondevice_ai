"""Everything written next to the pages: relays for the old addresses, 404, sitemaps, robots.txt, llms.txt."""
import json
import shutil
from html import escape

from . import layout
from .site import ROOT, SITE

RELAYS = {"index.html": "home", "privacy.html": "privacy", "support.html": "support", "choices.html": "your-choices"}
STATIC_ASSETS = ("site.css", "mark.svg")


def write(path, text):
    target = ROOT / path.lstrip("/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def clean(site):
    for code in site.languages:
        shutil.rmtree(ROOT / code, ignore_errors=True)


def pages(site):
    for code in site.languages:
        for page in site.pages[code].values():
            body = page["body"]()
            write(page["path"] + "index.html", layout.document(site, page, body))


def relays(site):
    lang = site.default_language
    locale = site.locales[lang]
    for name, page_id in RELAYS.items():
        target = site.pages[lang][page_id]
        url = site.absolute(target["path"])
        others = "".join(
            f'<li><a href="{site.href(code, page_id)}" hreflang="{code}" lang="{code}">{site.pages[code][page_id]["h1"]}</a></li>'
            for code in site.languages if page_id in site.pages[code]
        )
        write(name, f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(target["title"], quote=False)}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={site.href(lang, page_id)}">
<link rel="stylesheet" href="{site.asset("site.css")}">
</head>
<body class="relay">
<main id="main"><div class="body">
<p>{locale.t("relay.moved")}</p>
<ul class="links">{others}</ul>
</div></main>
</body>
</html>
""")


def not_found(site):
    lang = site.default_language
    locale = site.locales[lang]
    page = {"id": "404", "lang": lang, "kind": "reference", "section": None, "noindex": True, "path": "/404.html",
            "label": locale.t("notfound.h1"), "title": locale.t("notfound.title"), "h1": locale.t("notfound.h1"),
            "description": locale.t("notfound.description"), "updated": site.catalog.benchmark["day"], "crumbs": []}
    homes = "".join(f"<li>{link}</li>" for link in layout.language_links(site, page))
    hubs = "".join(f"<li>{site.link(lang, page_id)}</li>" for page_id in ("features", "models", "devices/iphone", "devices/ipad", "guides", "support"))
    body = f'<p>{locale.t("notfound.text")}</p><ul class="links">{homes}</ul><ul class="links">{hubs}</ul>'
    write("404.html", layout.document(site, page, body))


def sitemaps(site):
    entries = []
    for code in site.languages:
        indexable = sorted(site.indexable(code), key=lambda page: page["path"])
        urls = "".join(f"<url><loc>{site.absolute(page['path'])}</loc><lastmod>{page['updated']}</lastmod></url>\n" for page in indexable)
        write(f"sitemap-{code}.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
              f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
        entries.append((f"sitemap-{code}.xml", max(page["updated"] for page in indexable)))
    children = "".join(f"<sitemap><loc>{site.absolute('/' + name)}</loc><lastmod>{day}</lastmod></sitemap>\n" for name, day in entries)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          f'<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{children}</sitemapindex>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {site.absolute('/sitemap.xml')}\n")


def llms(site):
    lang = site.default_language
    locale, catalog = site.locales[lang], site.catalog
    home = site.pages[lang]["home"]
    lines = [f"# {site.config['siteName']}", "", f"> {home['description']}", "",
             locale.t("llms.facts", version=catalog.live_version, day=locale.day(catalog.release["releasedOn"]),
                      live=len(catalog.live_models), os=catalog.release["minimumOsVersion"].split(".")[0]), ""]
    for heading, ids in (("Pages", ["features", "models", "devices/iphone", "devices/ipad", "guides", "compare", "glossary", "whats-new", "support", "privacy"]),
                         ("Models", [f"models/{model['slug']}" for model in catalog.models])):
        lines.append(f"## {heading}")
        lines.append("")
        for page_id in ids:
            page = site.pages[lang][page_id]
            lines.append(f"- [{page['label']}]({site.absolute(page['path'])}): {page['description']}")
        lines.append("")
    write("llms.txt", "\n".join(lines))


def assets(site):
    for name in STATIC_ASSETS:
        (ROOT / "assets").mkdir(exist_ok=True)
        shutil.copyfile(SITE / "assets" / name, ROOT / "assets" / name)


def report(site):
    counts = {}
    for code in site.languages:
        kinds = {}
        for page in site.pages[code].values():
            kinds[page["kind"]] = kinds.get(page["kind"], 0) + 1
        counts[code] = {"total": len(site.pages[code]), "byKind": dict(sorted(kinds.items()))}
    catalog = site.catalog
    write("build.json", json.dumps({
        "base": site.base, "liveVersion": catalog.live_version, "catalogDay": catalog.benchmark["day"],
        "models": len(catalog.models), "pages": counts,
    }, indent=2) + "\n")
    return counts
