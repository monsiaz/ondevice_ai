"""Fills the {{tokens}} of a content file from the catalog, formatted for the language."""
import re
from html import escape

TOKEN = re.compile(r"\{\{([a-z_]+)(?::([a-z0-9-]+))?\}\}")


def values(site, lang):
    catalog, locale = site.catalog, site.locales[lang]
    live = catalog.live_models
    sizes = [model["downloadBytes"] for model in live]
    following = catalog.next_version
    live_languages = [locale.strings["languages"][code] for code in catalog.version(catalog.live_version)["languages"]]
    return {
        "live_version": catalog.live_version,
        "live_date": locale.day(catalog.release["releasedOn"]),
        "next_version": following["version"] if following else catalog.live_version,
        "models_live": str(len(live)),
        "models_total": str(len(catalog.models)),
        "smallest_live_download": locale.size(min(sizes)),
        "largest_live_download": locale.size(max(sizes)),
        "iphones_total": str(len(catalog.kind_devices("iphone"))),
        "ipads_total": str(len(catalog.kind_devices("ipad"))),
        "ai_devices_total": str(sum(1 for device in catalog.devices if device["appleIntelligence"])),
        "benchmark_day": locale.day(catalog.benchmark["day"]),
        "live_languages": locale.sentence_list(live_languages),
        "live_models_list": locale.sentence_list(model["name"] for model in live),
    }


def model_value(site, lang, kind, slug):
    locale, model = site.locales[lang], site.catalog.by_slug[slug]
    if kind == "size":
        return locale.size(model["downloadBytes"])
    if kind == "memory":
        return locale.gibibytes(model["minimumMemoryBytes"])
    if kind == "context":
        return locale.tokens(model["contextTokens"])
    if kind == "score":
        return locale.t("score.value", passed=model["benchmark"]["qualityPassed"], total=model["benchmark"]["qualityTotal"])
    raise KeyError(kind)


def expand(site, lang, text):
    simple = values(site, lang)

    def replace(match):
        name, argument = match.groups()
        if name == "table":
            return match.group(0)
        if argument:
            return model_value(site, lang, name, argument)
        return simple[name]

    return TOKEN.sub(replace, text)


def unresolved(text):
    return [match.group(0) for match in TOKEN.finditer(text) if match.group(1) != "table"]
