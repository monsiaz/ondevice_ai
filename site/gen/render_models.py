"""Model hub, family pages and one page per model, all from the catalog."""
from . import parts
from .parts import esc, external


def title_fit(text, suffix=" | OnDeviceAI", limit=65):
    return text + suffix if len(text + suffix) <= limit else text


def register(site, lang):
    catalog, locale = site.catalog, site.locales[lang]
    day = catalog.benchmark["day"]
    families = catalog.page_families()
    model_ids = [f"models/{model['slug']}" for model in catalog.models]
    sizes = [model["downloadBytes"] for model in catalog.models]
    site.add({
        "id": "models", "lang": lang, "kind": "hub", "section": "models", "label": locale.t("nav.models"),
        "title": title_fit(locale.t("models.title", count=len(catalog.live_models))),
        "h1": locale.t("models.h1"),
        "description": locale.t("models.description", total=len(catalog.models), live=len(catalog.live_models),
                                smallest=locale.size(min(sizes)), largest=locale.size(max(sizes)),
                                version=catalog.live_version),
        "updated": day, "crumbs": [], "items": model_ids,
        "body": lambda: hub_body(site, lang),
    })
    for family, members in families:
        site.add({
            "id": f"models/family-{family.lower()}", "lang": lang, "kind": "family", "section": "models",
            "label": locale.t("family.label", family=family),
            "title": title_fit(locale.t("family.title", family=family, count=len(members))),
            "h1": locale.t("family.h1", family=family),
            "description": locale.t("family.description", family=family, publisher=members[0]["publisher"],
                                    count=len(members), smallest=locale.size(members[0]["downloadBytes"]),
                                    largest=locale.size(members[-1]["downloadBytes"]),
                                    licences=locale.sentence_list(sorted({m["license"]["name"] for m in members}))),
            "updated": day, "crumbs": ["models"], "items": [f"models/{m['slug']}" for m in members],
            "body": lambda family=family, members=members: family_body(site, lang, family, members),
        })
    for model in catalog.models:
        live = catalog.is_live(model)
        site.add({
            "id": f"models/{model['slug']}", "lang": lang, "kind": "model", "section": "models",
            "label": model["name"], "summary": catalog.summaries[model["summaryKey"]][lang],
            "title": title_fit(locale.t("model.title", name=model["name"])),
            "h1": locale.t("model.h1" if live else "model.h1_soon", name=model["name"]),
            "description": locale.t("model.description", name=model["name"], publisher=model["publisher"],
                                    size=locale.size(model["downloadBytes"]),
                                    memory=locale.gibibytes(model["minimumMemoryBytes"]),
                                    score=locale.t("score.value", passed=model["benchmark"]["qualityPassed"],
                                                   total=model["benchmark"]["qualityTotal"]),
                                    licence=model["license"]["name"]),
            "updated": day, "crumbs": ["models"],
            "lede": catalog.summaries[model["summaryKey"]][lang],
            "body": lambda model=model: model_body(site, lang, model),
        })


def hub_body(site, lang):
    catalog, locale = site.catalog, site.locales[lang]
    following = catalog.next_version
    html = [f"<p>{locale.t('models.intro', live=len(catalog.live_models), version=catalog.live_version)}</p>"]
    if following:
        html.append(f"<p>{locale.t('models.intro_next', count=len(catalog.models) - len(catalog.live_models), version=following['version'])}</p>")
    html.append(parts.table(parts.model_headers(locale), parts.model_rows(site, lang, catalog.models), locale.t("models.h1")))
    html.append(parts.measured_note(site, lang))
    html.append(f"<h2>{locale.t('models.families')}</h2>")
    html.append(parts.link_list(site, lang, [f"models/family-{name.lower()}" for name, _ in catalog.page_families()]))
    html.append(f"<h2>{locale.t('models.choose')}</h2>")
    html.append(f"<p>{locale.t('models.choose_text')}</p>")
    html.append(parts.link_list(site, lang, ["guides/best-llm-for-iphone", "devices/iphone", "devices/ipad", "guides/model-licenses"]))
    return "\n".join(html)


def family_body(site, lang, family, members):
    locale = site.locales[lang]
    html = [f"<p>{locale.t('family.intro', family=family, publisher=esc(members[0]['publisher']), count=len(members))}</p>"]
    html.append(parts.table(parts.model_headers(locale), parts.model_rows(site, lang, members), locale.t("family.h1", family=family)))
    html.append(parts.measured_note(site, lang))
    for model in members:
        html.append(f'<h2 id="{model["slug"]}">{esc(model["name"])}</h2>')
        html.append(f"<p>{esc(site.catalog.summaries[model['summaryKey']][lang])} {site.link(lang, 'models/' + model['slug'], locale.t('family.more', name=model['name']))}</p>")
    others = [f"models/family-{name.lower()}" for name, _ in site.catalog.page_families() if name != family]
    html.append(f"<h2>{locale.t('family.others')}</h2>")
    html.append(parts.link_list(site, lang, others + ["models"]))
    return "\n".join(html)


def model_body(site, lang, model):
    catalog, locale = site.catalog, site.locales[lang]
    bench, licence = model["benchmark"], model["license"]
    live = catalog.is_live(model)
    html = [f'<p class="state">{locale.t("model.state_live", version=catalog.live_version) if live else locale.t("model.state_soon", version=model["since"], live=catalog.live_version)}</p>']
    languages = locale.sentence_list(locale.strings["languages"].get(code, code) for code in model["languages"]) \
        if model["languages"] else locale.t("model.languages_none")
    strengths = locale.sentence_list(locale.t(f"strength.{name}") for name in model["strengths"])
    html.append(parts.facts([
        (locale.t("fact.publisher"), esc(model["publisher"])),
        (locale.t("fact.parameters"), f'{esc(model["parameterCount"])}, {locale.t("fact.quantization", bits=model["quantization"].split("-")[0])}'),
        (locale.t("fact.download"), locale.size(model["downloadBytes"])),
        (locale.t("fact.memory"), locale.gibibytes(model["minimumMemoryBytes"])),
        (locale.t("fact.context"), locale.tokens(model["contextTokens"])),
        (locale.t("fact.licence"), f'{external(licence["url"], licence["name"])} ({locale.t("licence." + licence["terms"])})'),
        (locale.t("fact.languages"), languages),
        (locale.t("fact.strengths"), strengths),
        (locale.t("fact.files"), external(f'https://huggingface.co/{model["id"]}', model["id"])),
    ]))
    html.append(f"<h2>{locale.t('model.quality')}</h2>")
    html.append(f"<p>{locale.t('model.quality_text', name=esc(model['name']), passed=bench['qualityPassed'], total=bench['qualityTotal'])}</p>")
    html.append(f"<h2>{locale.t('model.memory')}</h2>")
    html.append(f"<p>{locale.t('model.memory_text', peak=locale.size(bench['peakMemoryBytes']), minimum=locale.gibibytes(model['minimumMemoryBytes']))}</p>")
    running = catalog.groups_running(model)
    html.append("<p>" + locale.sentence_list(site.link(lang, f"devices/{group['slug']}") for group in running) + ".</p>")
    html.append(f"<h2>{locale.t('model.speed')}</h2>")
    html.append(speed_section(site, lang, model))
    html.append(parts.measured_note(site, lang))
    html.append(f"<h2>{locale.t('model.near')}</h2>")
    html.append(parts.link_list(site, lang, neighbours(site, model) + ["guides/best-llm-for-iphone"], described=True))
    return "\n".join(html)


def speed_section(site, lang, model):
    catalog, locale = site.catalog, site.locales[lang]
    html = []
    published = model["publishedSpeeds"]
    if published:
        rows = [[esc(speed["device"]), locale.speed(speed["tokensPerSecond"], 1), external(speed["url"], speed["source"])]
                for speed in published]
        html.append(f"<p>{locale.t('model.speed_published')}</p>")
        html.append(parts.table([locale.t("col.device"), locale.t("col.measured"), locale.t("col.source")], rows, locale.t("model.speed")))
    estimates = [(chip, catalog.estimate(chip, model), speed["basis"]) for chip, speed in catalog.chips.items() if speed]
    estimates = [item for item in estimates if item[1]]
    if estimates:
        rows = [[esc(chip), locale.t("speed.about", speed=locale.speed(value)), locale.t(f"basis.{basis}")]
                for chip, value, basis in estimates]
        html.append(f"<p>{locale.t('model.speed_estimates')}</p>")
        html.append(parts.table([locale.t("col.chip"), locale.t("col.estimate"), locale.t("col.basis")], rows, locale.t("col.estimate")))
    if not published and not estimates:
        html.append(f"<p>{locale.t('model.speed_none')}</p>")
    html.append(f"<p>{locale.t('model.speed_mac', speed=locale.speed(model['benchmark']['tokensPerSecond'], 1), chip=catalog.benchmark['chip'])}</p>")
    return "\n".join(html)


def neighbours(site, model):
    catalog = site.catalog
    index = catalog.models.index(model)
    by_size = [catalog.models[i] for i in (index - 1, index + 1) if 0 <= i < len(catalog.models)]
    family = [m for m in catalog.models if m["family"] == model["family"] and m is not model]
    ids = []
    if len(family) >= 1:
        ids.append(f"models/family-{model['family'].lower()}")
    for other in family + by_size:
        page_id = f"models/{other['slug']}"
        if page_id not in ids:
            ids.append(page_id)
    return ids
