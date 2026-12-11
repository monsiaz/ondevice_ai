# Changelog

Versions of the OnDeviceAI app, then changes to this repository. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Dates are ISO 8601.

## App

### [Unreleased]

Planned for version 2.1, which is not released.

#### Added

- A larger model library that shows what each model is good at, a quality score, and which models the device can run.
- Attachments: a file, a PDF or a photo, read on the device.
- Tables, lists and code blocks laid out properly in answers.
- Edit a message, regenerate an answer, copy it, share it, export a conversation as Markdown or PDF.
- Actions for Shortcuts and Siri.
- Face ID lock and ephemeral chats.
- Model downloads that continue in the background and resume.
- New settings and a short introduction at first launch.
- More interface languages: Simplified Chinese, Italian, Brazilian Portuguese, Japanese, Korean and Dutch.

### [2.0] - 2026-12-11

The app was rewritten. It requires iOS 26 or iPadOS 26.

#### Added

- Apple Intelligence on compatible devices, with nothing to download.
- Seven open models that run on the device: Llama 3.2 1B, Llama 3.2 3B, Qwen3 1.7B, Qwen3 4B, Qwen3.5 2B, SmolLM3 3B and Gemma 3n E2B. The size of each download is shown, and the app points out the model recommended for the device.
- A new interface, with formatted answers.
- History with search.
- Interface in English, French, Spanish and German.

### Earlier versions

These entries come from files that were in this repository before 2026-12-10 and are still in its git history (`CHANGELOG.md` and `RELEASE_NOTES_1.4.md` at commit `d7b30f8`). Nothing else is recorded here about versions between 1.2.0 and 2.0.

#### 1.4 - date not recorded

- Voice dictation and reading answers aloud, on the device.
- Conversation history with search, and a button to start a new conversation.
- Copy or share an answer from a long press.
- Settings for animations and message spacing.
- An "Ask OnDeviceAI" action for Siri and Shortcuts.
- French, Spanish and German translations.

#### 1.2.0 - 2025-09-28

- Apple Intelligence added next to the MLX models.
- The bundled model was removed; models are downloaded on demand.

#### 1.1.0 - 2025-09-27

- Recorded as the initial App Store release: MLX Swift integration, several language models, SwiftUI interface. The App Store gives 2025-09-29 as the first release date of the app.

#### 1.0.0 - 2025-09-26

- Initial development release: conversation interface and basic model management.

## Repository

### 2026-12-11

- Replaced the four hand-written pages with a site built by a small generator in `site/`: English and French, one page per model and per device range from `data/catalog.json`, guides, comparisons, glossary, version history and legal pages. The old addresses `index.html`, `privacy.html`, `support.html` and `choices.html` relay to the new pages.
- Added `data/release.json`, the version that is live on the App Store, and `site/refresh_release.py` to refresh it. The pages present anything from a later version as coming.
- Removed GSAP and the scroll animation: the pages run no script.
- Refreshed `data/catalog.json` to 17 models and added `data/catalog.sources.md`.
- Added `data/catalog.json`, `data/quality-questions.json` and `data/README.md`: the model and device data the app reads, and how each figure was obtained.
- Added `scripts/validate-catalog.py` and a workflow that runs it.
- Added `Packages/OnDeviceAICore`, a Swift package with the `Inference`, `ModelCatalog`, `ModelStore` and `Conversations` modules and their tests, and a workflow that builds and tests it.
- Added `scripts/check-strings.py`, the String Catalog completeness check.
- Added documentation under `docs/`.
- Rewrote `README.md`, restored `CONTRIBUTING.md` and added issue and pull request templates.

### 2026-12-10

- Redesigned the four pages around one line that draws itself as the reader scrolls. Added `home.css`, `line-path.js`, `assets/` and `vendor/gsap/`.
- Listed the seven downloadable models with their download sizes.
- Added the support email address to `support.html` and `privacy.html`.
- Removed `logo.png`. The logo now comes from `assets/logo.svg`.
- Rewrote `index.html`, `privacy.html`, `support.html` and `choices.html` to describe the rewritten app: Apple Intelligence or open models run with MLX, iOS 26 or later.
- Removed performance figures, device tiers and the old model list from the pages.
- Removed the screenshots of the previous interface from the pages.
- Replaced `README.md` and `LICENSES.md` with a description of the app and the list of its open source dependencies.
- Deleted `RELEASE_NOTES_1.4.md` and `CONTRIBUTING.md`, which described source code that is not in this repository.

### 2026-03-13

- Removed the app's source code from this repository and kept the website, screenshots and documentation (`1793f7c`).
- Removed the screen recordings (`c547410`).
- Removed the wrangler cache and added it to `.gitignore` (`595cd66`).
- Redesigned the landing page (`d7b30f8`).

[Unreleased]: https://github.com/monsiaz/ondevice_ai/compare/v2.0...HEAD
[2.0]: https://github.com/monsiaz/ondevice_ai/releases/tag/v2.0
