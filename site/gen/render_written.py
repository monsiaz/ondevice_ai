"""Pages written by hand in site/content: features, guides, comparisons, glossary, support and legal."""
from . import markdown, parts, tokens
from .parts import esc, external
from .render_devices import device_headers, device_rows

KINDS = {"features": "feature", "guides": "guide", "compare": "compare"}
LEGAL = ("privacy", "your-choices", "terms")


def register(site, lang):
    locale = site.locales[lang]
    written = site.content[lang]
    for page_id, fields in written.items():
        section, _, name = page_id.partition("/")
        is_hub = page_id in KINDS
        kind = "hub" if is_hub else KINDS.get(section, "legal" if page_id in LEGAL else "reference")
        children = [other for other in written if other.startswith(page_id + "/")] if is_hub else []
        site.add({
            "id": page_id, "lang": lang, "kind": kind,
            "section": section if section in KINDS else None,
            "label": locale.t(f"nav.{page_id}") if is_hub or not name else fields["h1"],
            "title": tokens.expand(site, lang, fields["title"]),
            "h1": tokens.expand(site, lang, fields["h1"]),
            "description": tokens.expand(site, lang, fields["description"]),
            "summary": tokens.expand(site, lang, fields["description"]) if name else None,
            "updated": fields["updated"],
            "crumbs": [section] if name else [],
            "items": children, "related": fields["related"],
            "body": lambda page_id=page_id, fields=fields, children=children: body(site, lang, page_id, fields, children),
        })


def body(site, lang, page_id, fields, children):
    locale = site.locales[lang]
    page = site.pages[lang][page_id]
    source = tokens.expand(site, lang, fields["body"])
    html, questions = markdown.render(source, site.resolve(lang), lambda name: block(site, lang, name))
    page["questions"] = questions
    pieces = [html]
    if children:
        pieces.append(f'<h2>{locale.t("hub.pages." + page_id)}</h2>')
        pieces.append(parts.link_list(site, lang, children, described=True))
    if page_id == "features":
        pieces.append(parts.screenshots(site, lang, "features"))
        pieces.append(coming_next(site, lang))
    if page["kind"] == "feature":
        pieces.append(parts.screenshots(site, lang, page_id))
    return "\n".join(piece for piece in pieces if piece)


def coming_next(site, lang, link=True):
    """The one block that describes the version in preparation. Empty once that version is live."""
    catalog, locale = site.catalog, site.locales[lang]
    following = catalog.next_version
    if not following:
        return ""
    notes = "".join(f"<li>{esc(note)}</li>" for note in following["notes"][lang])
    more = f'<p>{site.link(lang, "whats-new", locale.t("next.link"))}</p>' if link else ""
    return (f'<section class="next" aria-labelledby="next-title"><h2 id="next-title">'
            f'{locale.t("next.title", version=following["version"])}</h2>'
            f'<p>{locale.t("next.text", version=following["version"], live=catalog.live_version)}</p>'
            f'<ul>{notes}</ul>{more}</section>')


def block(site, lang, name):
    catalog, locale = site.catalog, site.locales[lang]
    kind, _, table_name = name.partition(":")
    if kind != "table":
        raise KeyError(f"unknown block {name}")
    if table_name == "apple_intelligence_devices":
        devices = [device for device in catalog.devices if device["appleIntelligence"]]
        return parts.table(device_headers(locale), device_rows(site, lang, devices), locale.t("table.apple_intelligence"))
    if table_name == "iphone_memory":
        return parts.table(device_headers(locale), device_rows(site, lang, catalog.kind_devices("iphone")), locale.t("table.iphone_memory"))
    if table_name == "live_models":
        return parts.table(parts.model_headers(locale), parts.model_rows(site, lang, catalog.live_models), locale.t("table.live_models"))
    if table_name == "model_licenses":
        return licence_table(site, lang)
    raise KeyError(f"unknown table {table_name}")


def licence_table(site, lang):
    locale = site.locales[lang]
    rows = [[
        site.link(lang, f"models/{model['slug']}", model["name"]), esc(model["publisher"]),
        external(model["license"]["url"], model["license"]["name"]),
        locale.t("licence." + model["license"]["terms"]), parts.status(site, lang, model),
    ] for model in site.catalog.models]
    headers = [locale.t(key) for key in ("col.model", "col.publisher", "col.licence", "col.terms", "col.in_app")]
    return parts.table(headers, rows, locale.t("table.model_licenses"))
