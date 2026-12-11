"""Small HTML pieces shared by the page renderers."""
from html import escape


def esc(text):
    return escape(str(text), quote=False)


def table(headers, rows, label):
    head = "".join(f'<th scope="col">{header}</th>' for header in headers)
    body = "".join(
        "<tr>" + f'<th scope="row">{row[0]}</th>' + "".join(f"<td>{cell}</td>" for cell in row[1:]) + "</tr>"
        for row in rows
    )
    wide = " wide" if len(headers) > 3 else ""
    return (f'<div class="table{wide}" role="region" tabindex="0" aria-label="{escape(label)}">'
            f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>")


def facts(pairs):
    rows = "".join(f"<div><dt>{name}</dt><dd>{value}</dd></div>" for name, value in pairs)
    return f'<dl class="facts">{rows}</dl>'


def link_list(site, lang, page_ids, described=False):
    items = []
    for page_id in page_ids:
        page = site.pages[lang][page_id]
        note = f'<span class="aside">{esc(page["summary"])}</span>' if described and page.get("summary") else ""
        items.append(f"<li>{site.link(lang, page_id)}{note}</li>")
    return f'<ul class="links">{"".join(items)}</ul>'


def external(url, label):
    return f'<a href="{escape(url)}" rel="noopener">{esc(label)}</a>'


def status(site, lang, model):
    locale = site.locales[lang]
    if site.catalog.is_live(model):
        return locale.t("status.today")
    return locale.t("status.from", version=model["since"])


def model_rows(site, lang, models, extra=None):
    locale = site.locales[lang]
    rows = []
    for model in models:
        row = [
            site.link(lang, f"models/{model['slug']}", model["name"]),
            esc(model["publisher"]),
            locale.size(model["downloadBytes"]),
            locale.gibibytes(model["minimumMemoryBytes"]),
            locale.t("score.value", passed=model["benchmark"]["qualityPassed"], total=model["benchmark"]["qualityTotal"]),
        ]
        row += extra(model) if extra else []
        row.append(status(site, lang, model))
        rows.append(row)
    return rows


def model_headers(locale, extra=()):
    return [locale.t(key) for key in ("col.model", "col.publisher", "col.download", "col.memory", "col.score")] \
        + list(extra) + [locale.t("col.in_app")]


def measured_note(site, lang):
    locale = site.locales[lang]
    return f'<p class="note">{locale.t("note.measured", day=locale.day(site.catalog.benchmark["day"]), machine=site.catalog.benchmark["chip"])} ' \
           f'{external(site.config["repository"] + "/blob/main/data/README.md", locale.t("note.method"))}</p>'


def screenshots(site, lang, slot):
    shots = [shot for shot in site.screenshots if shot["slot"] == slot and shot["lang"] == lang]
    if not shots:
        return f"<!-- screenshot slot: {slot} (data/screenshots.json has none) -->"
    figures = "".join(
        f'<figure><img src="{site.asset(shot["file"])}" width="{shot["width"]}" height="{shot["height"]}" '
        f'alt="{escape(shot["alt"])}" loading="lazy"><figcaption>{esc(shot["caption"])}</figcaption></figure>'
        for shot in shots
    )
    return f'<div class="shots">{figures}</div>'
