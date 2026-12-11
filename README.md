# OnDeviceAI

OnDeviceAI is a private chat assistant for iPhone and iPad. The language model runs on the device: Apple Intelligence where the device has it, or an open model that you download and run locally.

[Download on the App Store](https://apps.apple.com/app/id6753147230) · [Website](https://monsiaz.github.io/ondevice_ai/)

## What the app does

- Two ways to run a model, both on the device. Apple Intelligence needs a compatible device with Apple Intelligence turned on and nothing to download. Open models such as Llama, Qwen, SmolLM and Gemma are downloaded from Hugging Face and run with MLX.
- The app shows the size of each download and tells you when a model needs more memory than your device has.
- History with search, custom instructions, formatted answers, light and dark appearance.
- Once a model is on the device, chatting works without a connection.

## What stays on the device

- Your questions, the answers and your history. The app has no account, no server, no analytics and no advertising.
- The network is used only to download a model from Hugging Face when you ask for one. No conversation content is sent.

Details: [how it works](docs/how-it-works.md), [privacy](docs/privacy.md), [questions and answers](docs/faq.md).

## Versions

| | |
|---|---|
| Current version | 2.0, on the App Store since 2026-12-11 |
| Systems | iOS 26 and iPadOS 26 |
| Interface languages | English, French, Spanish, German |
| Upcoming 2.1 (not released) | adds Simplified Chinese, Italian, Brazilian Portuguese, Japanese, Korean and Dutch; see the Unreleased section of the [changelog](CHANGELOG.md) |

## What is in this repository

This repository holds the website, the public model data, the documentation and a selected part of the source code. **The rest of the application is closed source and is not published**: the two engines, the interface, the renderer of answers, the downloader and the build tooling.

| Path | Content | Open |
|---|---|---|
| [`site/`](site/README.md) | The generator of the website, its content files in English and French, and its tests | yes |
| `en/`, `fr/`, `assets/`, `index.html`, `sitemap.xml` and the other files at the root | The built website, served by GitHub Pages. Do not edit by hand: run `python3 site/build.py` | yes |
| [`data/`](data/README.md) | The catalog of models and devices the app reads, the questions of the quality check, and how each figure was obtained | yes |
| [`Packages/OnDeviceAICore/`](Packages/OnDeviceAICore/README.md) | Swift package: the contract between the app and its engines, catalog decoding and validation, the download state machine, the conversation store, with their tests | yes |
| [`scripts/`](scripts) | `validate-catalog.py` checks the data; `check-strings.py` checks that every language of a String Catalog is complete | yes |
| [`docs/`](docs) | How it works, privacy text, licences, FAQ, [engineering notes](docs/engineering-notes.md) | yes |
| Engines, interface, everything else in the app | | no |

No licence file is attached to this repository. The app is © Simon Azoulay, all rights reserved. Open source software used by the app and the licences of the models are listed in [LICENSES.md](LICENSES.md) and [docs/model-licences.md](docs/model-licences.md).

## Checks

```sh
python3 scripts/validate-catalog.py
swift test --package-path Packages/OnDeviceAICore
python3 site/build.py && python3 -m unittest discover -s site/tests
```

All three run on every pull request. The Swift package needs Swift 6.2 or later and macOS 26.

## Contributing and contact

Bug reports, wrong answers and model requests are welcome as [issues](https://github.com/monsiaz/ondevice_ai/issues). See [CONTRIBUTING.md](CONTRIBUTING.md).

Simon Azoulay, simon.azoulay.pro@gmail.com, [@SimonAzoulayFr](https://x.com/SimonAzoulayFr) on X.

© 2026 Simon Azoulay. All rights reserved.
