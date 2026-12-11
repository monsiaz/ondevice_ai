# Site generator

`python3 site/build.py` reads `data/` and `site/content/` and writes the pages at the root of the repository, which GitHub Pages serves. `python3 -m unittest discover -s site/tests -t .` checks the result. Python 3.9 standard library only.

The public address lives in one place: `base` in `site/config.json`. Moving to a custom domain means changing that value, adding a `CNAME` file and rebuilding.

## Content files

One file per written page and per language: `site/content/<lang>/<section>/<id>.md`. The `id` (the file name) is the same in every language; the `slug` is translated. A page exists in a language only if its file exists.

```
slug: llm-sur-iphone
title: Faire tourner un LLM sur iPhone | OnDeviceAI
h1: Un modèle de langage sur votre iPhone, étape par étape
description: One sentence, 110 to 165 characters, unique on the site.
updated: 2026-12-11
related: features/offline, guides/best-llm-for-iphone
---
Body
```

`title` is 30 to 65 characters and differs from `h1`. `related` lists page ids shown as links at the end of the page.

Body syntax, a small subset of Markdown:

- `## Heading` and `### Heading`
- paragraphs separated by a blank line
- `- item` and `1. item` lists
- `**bold**`, `` `code` ``
- `[text](page:guides/ai-without-internet)` for an internal link, `[text](https://…)` for an external one
- tables with `| a | b |` rows; the first row is the header, the `|---|` row is required
- `?? A question` followed by one paragraph: a question shown on the page and listed in the `FAQPage` data
- `> text` for a note set apart (sources, dates, what is not known)

## Page ids

`home`, `features`, `features/<id>`, `models`, `models/family-<family>`, `models/<model-slug>`, `devices/iphone`, `devices/ipad`, `devices/<device-slug>`, `guides`, `guides/<id>`, `compare`, `compare/<id>`, `glossary`, `whats-new`, `support`, `privacy`, `your-choices`, `terms`, `licenses`.

Model slugs come from the model name (`Qwen3.5 0.8B` gives `qwen3-5-0-8b`). Device slugs are listed in `site/data/device-groups.json`.

## Figures

No figure from the catalog is typed in a content file. Use a token; the build fills it in from `data/catalog.json` and `data/release.json` and formats it for the language.

| Token | Value |
|---|---|
| `{{live_version}}`, `{{live_date}}`, `{{next_version}}` | version on the App Store, its date, the version in preparation |
| `{{models_live}}`, `{{models_total}}` | models offered by the live version, models in the catalog |
| `{{smallest_live_download}}`, `{{largest_live_download}}` | download sizes among the live models |
| `{{size:<model-slug>}}`, `{{memory:<model-slug>}}`, `{{context:<model-slug>}}`, `{{score:<model-slug>}}` | one model's download size, minimum memory, context window, quality score |
| `{{iphones_total}}`, `{{ipads_total}}`, `{{ai_devices_total}}` | devices in the catalog, devices with Apple Intelligence |
| `{{benchmark_day}}` | day the catalog figures were measured |
| `{{live_languages}}` | interface languages of the live version |
| `{{live_models_list}}` | names of the live models, as a sentence fragment |
| `{{table:apple_intelligence_devices}}`, `{{table:iphone_memory}}`, `{{table:live_models}}`, `{{table:model_licenses}}` | tables built from the catalog, on a line of their own |

## Release wording

`data/release.json` holds the version that is live on the App Store. `python3 site/refresh_release.py` reads it from the App Store. A model or a block marked for a later version is shown as "coming in" that version until the live version reaches it.
