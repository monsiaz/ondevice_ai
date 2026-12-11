"""The HTML document around a page body: head, header, page title, footer."""
from html import escape

from . import parts, structured
from .parts import esc

NAV = ("features", "models", "devices/iphone", "guides")
FOOTER = ("compare", "glossary", "whats-new", "support", "privacy", "terms")
MARK_SIZE = (2148, 1786)


def head(site, page):
    lang, locale = page["lang"], site.locales[page["lang"]]
    url = site.absolute(page["path"])
    image = site.absolute(f"/assets/{structured.og_image(page)}")
    lines = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(page['title'])}</title>",
        f'<meta name="description" content="{escape(page["description"])}">',
        f'<link rel="canonical" href="{url}">',
    ]
    if page.get("noindex"):
        lines.append('<meta name="robots" content="noindex">')
    else:
        alternates = site.alternates(page["id"])
        for code, other in alternates:
            lines.append(f'<link rel="alternate" hreflang="{code}" href="{site.absolute(other["path"])}">')
        default = site.pages[site.default_language].get(page["id"])
        if default:
            lines.append(f'<link rel="alternate" hreflang="x-default" href="{site.absolute(default["path"])}">')
    og_locale = next(l["ogLocale"] for l in site.config["languages"] if l["code"] == lang)
    data = structured.graph(site, page).replace("</", "<\\/")
    lines += [
        f'<meta property="og:type" content="{"article" if page["kind"] == "guide" else "website"}">',
        f'<meta property="og:site_name" content="{site.config["siteName"]}">',
        f'<meta property="og:locale" content="{og_locale}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:title" content="{escape(page["title"])}">',
        f'<meta property="og:description" content="{escape(page["description"])}">',
        f'<meta property="og:image" content="{image}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{escape(locale.t("og.alt"))}">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#E9EDF3" media="(prefers-color-scheme: light)">',
        '<meta name="theme-color" content="#0B1226" media="(prefers-color-scheme: dark)">',
        f'<link rel="icon" type="image/png" href="{site.asset("favicon.png")}">',
        f'<link rel="apple-touch-icon" href="{site.asset("apple-touch-icon.png")}">',
        f'<link rel="stylesheet" href="{site.asset("site.css")}">',
        f'<script type="application/ld+json">{data}</script>',
    ]
    return "\n".join(lines)


def language_links(site, page):
    links = []
    for language in site.config["languages"]:
        code = language["code"]
        target = page["id"] if page["id"] in site.pages[code] else "home"
        current = ' aria-current="true"' if code == page["lang"] else ""
        links.append(f'<a href="{site.href(code, target)}" hreflang="{language["hreflang"]}" lang="{code}"{current}>{language["name"]}</a>')
    return links


def header(site, page):
    lang, locale = page["lang"], site.locales[page["lang"]]
    items = []
    for page_id in NAV:
        section = page_id.split("/")[0]
        current = ' aria-current="page"' if page["id"] == page_id else (' aria-current="true"' if page.get("section") == section else "")
        items.append(f'<li><a href="{site.href(lang, page_id)}"{current}>{locale.t("nav." + section)}</a></li>')
    name = next(l["name"] for l in site.config["languages"] if l["code"] == lang)
    languages = "".join(f"<li>{link}</li>" for link in language_links(site, page))
    return f"""<a class="skip" href="#main">{locale.t("skip")}</a>
<header class="top">
<a class="brand" href="{site.href(lang, "home")}">{site.config["siteName"]}</a>
<nav aria-label="{escape(locale.t("nav.label"))}"><ul>{"".join(items)}</ul></nav>
<details class="lang"><summary aria-label="{escape(locale.t("lang.label"))}: {name}">{name}</summary><ul>{languages}</ul></details>
</header>"""


def title_block(site, page):
    lang, locale = page["lang"], site.locales[page["lang"]]
    crumbs = ""
    if page["kind"] != "home":
        trail = ["home"] + page["crumbs"]
        links = "".join(f"<li>{site.link(lang, page_id)}</li>" for page_id in trail)
        crumbs = f'<nav class="crumbs" aria-label="{escape(locale.t("crumbs.label"))}"><ol>{links}<li aria-current="page">{esc(page["label"])}</li></ol></nav>'
    h1 = esc(page["h1"])
    if page["kind"] == "home":
        h1 = locale.t("home.h1_marked")
    width, height = (150, 125) if page["kind"] == "home" else (84, 70)
    lede = f'<p class="lede">{esc(page["lede"])}</p>' if page.get("lede") else ""
    return f"""{crumbs}
<div class="title"><h1>{h1}</h1><img class="mark" src="{site.asset("mark.svg")}" width="{width}" height="{height}" alt=""></div>
{lede}"""


def footer(site, page):
    lang, locale = page["lang"], site.locales[page["lang"]]
    links = "".join(f"<li>{site.link(lang, page_id, locale.t('nav.' + page_id))}</li>" for page_id in FOOTER)
    languages = "".join(f"<li>{link}</li>" for link in language_links(site, page))
    return f"""<footer class="bottom">
<nav aria-label="{escape(locale.t("footer.label"))}"><ul>{links}</ul></nav>
<ul class="langs">{languages}</ul>
<ul class="meta"><li><a href="{site.base_path}/sitemap.xml">{locale.t("footer.sitemap")}</a></li><li>{parts.external(site.config["repository"], locale.t("footer.repository"))}</li><li>{parts.external(site.config["appStoreUrl"], "App Store")}</li></ul>
<p>{locale.t("footer.legal", author=site.config["author"])}</p>
<p>{locale.t("footer.trademarks")}</p>
</footer>"""


def related(site, page):
    lang, locale = page["lang"], site.locales[page["lang"]]
    ids = [page_id for page_id in page.get("related", []) if page_id in site.pages[lang]]
    if not ids:
        return ""
    return f'<aside class="related"><h2>{locale.t("related")}</h2>{parts.link_list(site, lang, ids)}</aside>'


def document(site, page, body):
    locale = site.locales[page["lang"]]
    updated = "" if page["kind"] == "home" or page.get("noindex") else \
        f'<p class="updated">{locale.t("updated", day=locale.day(page["updated"]))}</p>'
    return f"""<!doctype html>
<html lang="{page["lang"]}">
<head>
{head(site, page)}
</head>
<body class="{page["kind"]}">
{header(site, page)}
<main id="main">
{title_block(site, page)}
<div class="body">
{body}
{related(site, page)}
{updated}
</div>
</main>
{footer(site, page)}
</body>
</html>
"""
