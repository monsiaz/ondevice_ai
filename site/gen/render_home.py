"""Home page, version history and licences: generated pages that are not one per catalog entry."""
from . import parts
from .parts import esc, external
from .render_written import coming_next, licence_table

HOME_DEVICES = ("iphone-18-pro", "iphone-17-pro", "iphone-17", "iphone-16", "iphone-15-and-14", "ipad-pro")
HOME_GUIDES = ("guides/run-llm-on-iphone", "guides/best-llm-for-iphone", "guides/ai-without-internet")
SOFTWARE = (
    ("mlx-swift", "https://github.com/ml-explore/mlx-swift", "MIT License"),
    ("mlx-swift-lm", "https://github.com/ml-explore/mlx-swift-lm", "MIT License"),
    ("swift-transformers", "https://github.com/huggingface/swift-transformers", "Apache License 2.0"),
    ("swift-huggingface", "https://github.com/huggingface/swift-huggingface", "Apache License 2.0"),
)


def register(site, lang):
    catalog, locale = site.catalog, site.locales[lang]
    release = catalog.release
    site.add({
        "id": "home", "lang": lang, "kind": "home", "section": None, "label": locale.t("nav.home"),
        "title": locale.t("home.title"), "h1": locale.t("home.h1"),
        "description": locale.t("home.description", live=len(catalog.live_models)),
        "lede": locale.t("home.lede"),
        "updated": max(release["releasedOn"], catalog.benchmark["day"]), "crumbs": [],
        "body": lambda: home_body(site, lang),
    })
    site.add({
        "id": "whats-new", "lang": lang, "kind": "reference", "section": None, "label": locale.t("nav.whats-new"),
        "title": locale.t("whatsnew.title", version=catalog.live_version), "h1": locale.t("whatsnew.h1"),
        "description": locale.t("whatsnew.description", version=catalog.live_version, day=locale.day(release["releasedOn"]),
                                live=len(catalog.live_models)),
        "updated": release["releasedOn"], "crumbs": [],
        "body": lambda: whats_new_body(site, lang),
    })
    site.add({
        "id": "licenses", "lang": lang, "kind": "legal", "section": None, "label": locale.t("nav.licenses"),
        "title": locale.t("licenses.title"), "h1": locale.t("licenses.h1"),
        "description": locale.t("licenses.description", total=len(catalog.models)),
        "updated": catalog.benchmark["day"], "crumbs": [],
        "body": lambda: licenses_body(site, lang),
    })


def store_link(site, lang):
    locale = site.locales[lang]
    return (f'<a class="store" href="{site.config["appStoreUrl"]}" rel="noopener">{locale.t("store.cta")}</a>'
            f'<span class="aside">{locale.t("store.note", os=site.catalog.release["minimumOsVersion"].split(".")[0])}</span>')


def home_body(site, lang):
    catalog, locale = site.catalog, site.locales[lang]
    live = catalog.live_models
    html = [f'<p class="cta">{store_link(site, lang)}</p>', parts.screenshots(site, lang, "home")]

    html.append(f'<section><h2>{locale.t("home.engines")}</h2>')
    html.append(f'<p>{locale.t("home.engine_apple")} {site.link(lang, "features/apple-intelligence", locale.t("home.engine_apple_link"))}</p>')
    html.append(f'<p>{locale.t("home.engine_open", live=len(live))} {site.link(lang, "features/model-library", locale.t("home.engine_open_link"))}</p></section>')

    html.append(f'<section><h2>{locale.t("home.models", live=len(live))}</h2>')
    rows = [[site.link(lang, f"models/{m['slug']}", m["name"]), esc(m["publisher"]), esc(catalog.summaries[m["summaryKey"]][lang]),
             locale.size(m["downloadBytes"])] for m in live]
    html.append(parts.table([locale.t(k) for k in ("col.model", "col.publisher", "col.what", "col.download")], rows, locale.t("home.models", live=len(live))))
    html.append(f'<p>{site.link(lang, "models", locale.t("home.models_link", total=len(catalog.models)))}</p></section>')

    html.append(f'<section><h2>{locale.t("home.devices")}</h2><p>{locale.t("home.devices_text")}</p>')
    html.append(parts.link_list(site, lang, [f"devices/{slug}" for slug in HOME_DEVICES], described=True))
    html.append(f'<p>{site.link(lang, "devices/iphone", locale.t("home.devices_iphone"))} {site.link(lang, "devices/ipad", locale.t("home.devices_ipad"))}</p></section>')

    html.append(f'<section><h2>{locale.t("home.private")}</h2><p>{locale.t("home.private_text")}</p>')
    features = [page_id for page_id in site.pages[lang] if page_id.startswith("features/")]
    html.append(parts.link_list(site, lang, features, described=True))
    html.append(f'<p>{site.link(lang, "features", locale.t("home.features_link"))}</p></section>')

    html.append(f'<section><h2>{locale.t("home.guides")}</h2>')
    html.append(parts.link_list(site, lang, [g for g in HOME_GUIDES if g in site.pages[lang]], described=True))
    html.append(f'<p>{site.link(lang, "guides", locale.t("home.guides_link"))}</p></section>')

    html.append(coming_next(site, lang))
    html.append(f'<section><h2>{locale.t("home.try")}</h2><p class="cta">{store_link(site, lang)}</p></section>')
    return "\n".join(piece for piece in html if piece)


def whats_new_body(site, lang):
    catalog, locale = site.catalog, site.locales[lang]
    html = [f"<p>{locale.t('whatsnew.intro', version=catalog.live_version, day=locale.day(catalog.release['releasedOn']), checked=locale.day(catalog.release['checkedOn']))}</p>"]
    html.append(coming_next(site, lang, link=False))
    for version in reversed(catalog.versions):
        if version["version"] == (catalog.next_version or {}).get("version"):
            continue
        current = version["version"] == catalog.live_version
        mark = f' <mark>{locale.t("whatsnew.current")}</mark>' if current else ""
        html.append(f'<h2 id="v{version["version"].replace(".", "-")}">{locale.t("whatsnew.version", version=version["version"])}{mark}</h2>')
        if version.get("date"):
            html.append(f'<p class="aside">{locale.day(version["date"])}</p>')
        html.append("<ul>" + "".join(f"<li>{esc(note)}</li>" for note in version["notes"][lang]) + "</ul>")
        names = [m for m in catalog.models if m["since"] == version["version"]]
        if names:
            html.append(f"<p>{locale.t('whatsnew.models', names=locale.sentence_list(site.link(lang, 'models/' + m['slug'], m['name']) for m in names))}</p>")
    html.append(f"<h2>{locale.t('whatsnew.earlier')}</h2>")
    html.append(f"<p>{locale.t('whatsnew.earlier_text')} {external(site.config['repository'] + '/blob/main/CHANGELOG.md', 'CHANGELOG.md')}</p>")
    return "\n".join(piece for piece in html if piece)


def licenses_body(site, lang):
    locale = site.locales[lang]
    rows = [[external(url, name), esc(licence)] for name, url, licence in SOFTWARE]
    html = [f"<p>{locale.t('licenses.intro')}</p>"]
    html.append(f"<h2>{locale.t('licenses.software')}</h2>")
    html.append(parts.table([locale.t("col.project"), locale.t("col.licence")], rows, locale.t("licenses.software")))
    html.append(f"<h2>{locale.t('licenses.models')}</h2>")
    html.append(f"<p>{locale.t('licenses.models_text')}</p>")
    html.append(licence_table(site, lang))
    html.append(f"<p>{site.link(lang, 'guides/model-licenses', locale.t('licenses.guide'))}</p>")
    html.append(f"<h2>{locale.t('licenses.trademarks')}</h2>")
    html.append(f"<p>{locale.t('licenses.trademarks_text')}</p>")
    return "\n".join(html)
