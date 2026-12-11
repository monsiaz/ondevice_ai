"""iPhone and iPad hubs and one page per device range, all from the catalog."""
from . import parts
from .catalog import fits
from .parts import esc, external
from .render_models import title_fit


def group_label(locale, group):
    return locale.strings["device_labels"].get(group["slug"], group["label"])


def memories(group):
    return sorted({device["memoryGB"] for device in group["devices"]}, reverse=True)


def register(site, lang):
    catalog, locale = site.catalog, site.locales[lang]
    day = catalog.benchmark["day"]
    for kind in ("iphone", "ipad"):
        groups = [group for group in catalog.groups if group["kind"] == kind]
        devices = catalog.kind_devices(kind)
        site.add({
            "id": f"devices/{kind}", "lang": lang, "kind": "hub", "section": "devices",
            "label": locale.t(f"devices.{kind}.label"),
            "title": title_fit(locale.t(f"devices.{kind}.title")),
            "h1": locale.t(f"devices.{kind}.h1"),
            "description": locale.t(f"devices.{kind}.description", count=len(devices),
                                    tiers=locale.sentence_list(str(m) for m in sorted({d["memoryGB"] for d in devices})),
                                    unit=locale.t("unit.gb"),
                                    ai=sum(1 for d in devices if d["appleIntelligence"])),
            "updated": day, "crumbs": [], "items": [f"devices/{group['slug']}" for group in groups],
            "body": lambda kind=kind: hub_body(site, lang, kind),
        })
        for group in groups:
            label = group_label(locale, group)
            sizes = memories(group)
            fitting = len(catalog.models_fitting(sizes[0]))
            if len(sizes) == 1:
                title = locale.t("device.title", name=label, memory=locale.gigabytes(sizes[0]))
            else:
                title = locale.t("device.title_range", name=label)
            site.add({
                "id": f"devices/{group['slug']}", "lang": lang, "kind": "device", "section": "devices",
                "label": label, "title": title_fit(title),
                "h1": locale.t("device.h1", name=locale.sentence_list(names_short(group)) if kind == "iphone" else label),
                "description": locale.t("device.description" if len(sizes) == 1 else "device.description_range", name=label,
                                        memory=locale.sentence_list(locale.gigabytes(m) for m in reversed(sizes)),
                                        chips=locale.sentence_list(catalog.group_chips(group)[:3]),
                                        count=fitting, total=len(catalog.models)),
                "summary": locale.t("device.summary", memory=locale.sentence_list(locale.gigabytes(m) for m in reversed(sizes)), count=fitting, total=len(catalog.models)),
                "updated": day, "crumbs": [f"devices/{kind}"],
                "body": lambda group=group: device_body(site, lang, group),
            })


def names_short(group):
    """iPhone 18 Pro, iPhone 18 Pro Max -> iPhone 18 Pro, Pro Max."""
    names = [device["name"] for device in group["devices"]]
    first = names[0]
    stem = " ".join(first.split(" ")[:2])
    return [first] + [name[len(stem) + 1:] if name.startswith(stem + " ") and len(names) <= 2 else name for name in names[1:]]


def yes_no(locale, value):
    return locale.t("yes") if value else locale.t("no")


def device_rows(site, lang, devices, link=True):
    catalog, locale = site.catalog, site.locales[lang]
    rows = []
    for device in devices:
        group = catalog.group_of(device["name"])
        name = site.link(lang, f"devices/{group['slug']}", device["name"]) if link and group else esc(device["name"])
        rows.append([
            name, str(device["year"]), esc(device["chip"]), locale.gigabytes(device["memoryGB"]),
            yes_no(locale, device["appleIntelligence"]),
            locale.t("device.fit_count", count=len(catalog.models_fitting(device["memoryGB"])), total=len(catalog.models)),
        ])
    return rows


def device_headers(locale):
    return [locale.t(key) for key in ("col.device", "col.year", "col.chip", "col.device_memory", "col.apple_intelligence", "col.models_fit")]


def hub_body(site, lang, kind):
    catalog, locale = site.catalog, site.locales[lang]
    devices = catalog.kind_devices(kind)
    other = "ipad" if kind == "iphone" else "iphone"
    html = [f"<p>{locale.t(f'devices.{kind}.intro', count=len(devices), total=len(catalog.models), live=len(catalog.live_models), version=catalog.live_version)}</p>"]
    html.append(parts.table(device_headers(locale), device_rows(site, lang, devices), locale.t(f"devices.{kind}.h1")))
    html.append(f'<p class="note">{locale.t("devices.memory_note")}</p>')
    html.append(f"<h2>{locale.t('devices.ranges')}</h2>")
    html.append(parts.link_list(site, lang, [f"devices/{g['slug']}" for g in catalog.groups if g["kind"] == kind], described=True))
    html.append(f"<h2>{locale.t('devices.speed')}</h2>")
    html.append(f"<p>{locale.t('devices.speed_text', chips=locale.sentence_list(chip for chip, speed in catalog.chips.items() if speed))}</p>")
    html.append(f"<h2>{locale.t('devices.more')}</h2>")
    html.append(parts.link_list(site, lang, [f"devices/{other}", "guides/apple-intelligence-supported-devices", "guides/iphone-ram", "models"]))
    return "\n".join(html)


def device_body(site, lang, group):
    catalog, locale = site.catalog, site.locales[lang]
    sizes = memories(group)
    chips = catalog.group_chips(group)
    with_ai = [d for d in group["devices"] if d["appleIntelligence"]]
    html = []
    if len(with_ai) == len(group["devices"]):
        html.append(f"<p>{locale.t('device.ai_all')} {site.link(lang, 'features/apple-intelligence', locale.t('device.ai_link'))}</p>")
    elif not with_ai:
        html.append(f"<p>{locale.t('device.ai_none')} {site.link(lang, 'guides/apple-intelligence-alternative', locale.t('device.ai_none_link'))}</p>")
    else:
        html.append(f"<p>{locale.t('device.ai_some', names=locale.sentence_list(esc(d['name']) for d in with_ai))}</p>")
    html.append(parts.table(device_headers(locale), device_rows(site, lang, group["devices"], link=False), group_label(locale, group)))
    html.append(f'<p class="note">{locale.t("devices.memory_note")}</p>')

    html.append(f"<h2>{locale.t('device.models')}</h2>")
    speed_chips = [chip for chip in chips if catalog.chips.get(chip)]
    fit_headers = [locale.t("col.fits_in", memory=locale.gigabytes(size)) for size in sizes] if len(sizes) > 1 else []
    estimate_headers = [locale.t("col.estimate_on", chip=chip) for chip in speed_chips]

    def extra(model):
        cells = [yes_no(locale, fits(model, size)) for size in sizes] if len(sizes) > 1 else []
        for chip in speed_chips:
            value = catalog.estimate(chip, model)
            cells.append(locale.t("speed.about", speed=locale.speed(value)) if value else locale.t("speed.none"))
        return cells

    listed = catalog.models if len(sizes) > 1 else catalog.models_fitting(sizes[0])
    if len(sizes) > 1:
        html.append(f"<p>{locale.t('device.models_range')}</p>")
    else:
        html.append(f"<p>{locale.t('device.models_text', count=len(listed), total=len(catalog.models), memory=locale.gigabytes(sizes[0]))}</p>")
    html.append(parts.table(parts.model_headers(locale, fit_headers + estimate_headers), parts.model_rows(site, lang, listed, extra), locale.t("device.models")))
    too_big = [m for m in catalog.models if not fits(m, sizes[0])]
    if too_big and len(sizes) == 1:
        html.append(f"<p>{locale.t('device.too_big', names=locale.sentence_list(site.link(lang, 'models/' + m['slug'], m['name']) for m in too_big))}</p>")

    html.append(f"<h2>{locale.t('device.speed')}</h2>")
    published = catalog.published_speeds(group)
    if published:
        rows = [[site.link(lang, f"models/{model['slug']}", model["name"]), esc(speed["device"]),
                 locale.speed(speed["tokensPerSecond"], 1), external(speed["url"], speed["source"])] for model, speed in published]
        html.append(f"<p>{locale.t('device.speed_published')}</p>")
        html.append(parts.table([locale.t("col.model"), locale.t("col.device"), locale.t("col.measured"), locale.t("col.source")], rows, locale.t("device.speed")))
    for chip in speed_chips:
        html.append(f"<p>{locale.t('device.speed_' + catalog.chips[chip]['basis'], chip=chip)}</p>")
    if not published and not speed_chips:
        html.append(f"<p>{locale.t('device.speed_none', chips=locale.sentence_list(chips))}</p>")
    html.append(parts.measured_note(site, lang))

    html.append(f"<h2>{locale.t('device.near')}</h2>")
    html.append(parts.link_list(site, lang, siblings(site, group) + ["guides/apple-intelligence-supported-devices"], described=True))
    return "\n".join(html)


def siblings(site, group):
    same_kind = [g for g in site.catalog.groups if g["kind"] == group["kind"]]
    index = same_kind.index(group)
    near = [same_kind[i] for i in (index - 1, index + 1) if 0 <= i < len(same_kind)]
    same_memory = [g for g in site.catalog.groups if g is not group and memories(g)[0] == memories(group)[0]]
    ids = []
    for other in near + same_memory:
        page_id = f"devices/{other['slug']}"
        if page_id not in ids:
            ids.append(page_id)
    return ids[:5] + [f"devices/{group['kind']}"]
