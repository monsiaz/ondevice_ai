<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/readme/header-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/readme/header-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/header-dark.svg">
  <img src="assets/readme/header-light.svg" alt="OnDeviceAI. Language models that run on the phone itself." width="100%">
</picture>

# OnDeviceAI

OnDeviceAI is a chat app whose language models run on the phone: Apple Intelligence where the device has it, or one of 18 open models downloaded once from Hugging Face. It has no account, no analytics and no advertising, and a conversation stays on the device.

<a href="https://apps.apple.com/app/id6753147230"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/app-store-badge-white.svg"><img src="assets/readme/app-store-badge-black.svg" alt="Download on the App Store" height="44"></picture></a>

Version 3.0.1 is on the App Store for iPhone and iPad. The Android app is built and signed, and has not been submitted to Google Play yet.

The apps are closed source. This repository holds its public model data, a slice of the iOS core as a Swift package, and code examples of the patterns both apps use.

Page: https://ondevice.azcode.tech/en/

## Input and output

### In this repository

| Path | Content |
|---|---|
| [`examples/swift`](examples/swift) | Three patterns from the iOS app, written for this repository: which models fit a device, tokens streamed into a chat view model, a download state machine that resumes. `swift test --package-path examples/swift` |
| [`examples/kotlin`](examples/kotlin) | The same three on Android: fit by memory, a `Flow` of tokens collected into a `StateFlow`, a download that finds its place again after the process was killed. `./gradlew test` |
| [`Packages/OnDeviceAICore`](Packages/OnDeviceAICore) | Swift package published with version 2.0: the engine contract, catalogue decoding, the download state machine and the conversation store, with their tests |
| [`data`](data) | Catalogue snapshot of 11 December 2026 (17 models), the 30 questions, and how each figure was obtained |
| [`scripts`](scripts) | Checks for the catalogue data and for the [completeness of a String Catalog](docs/string-catalog-check.md) |

The website this repository used to serve on GitHub Pages now lives at ondevice.azcode.tech, and every old address redirects to its new page.

### What runs on the device, and what leaves it

From the [privacy policy](https://ondevice.azcode.tech/en/privacy/), updated on 23 December 2026.

On the device: every answer is generated there. Conversations, settings and downloaded models are stored there and nowhere else. In voice mode on iPhone, iOS turns speech into text on the device and the audio is not recorded.

The app opens a connection in two cases, both started by the person:

- Downloading a model from Hugging Face. The request names the model file and carries an IP address, as any connection does. It contains nothing from a conversation.
- On Android, sending a report about an answer. It carries the text of the answer, the reason chosen, the model name, the app version and its language, plus the question and a comment if the person adds them. No account, no name, no device identifier. AZCODE keeps a report 12 months at most. On iPhone and iPad a report is an email sent from the person's own mail app.

Once a model is on the device, chatting needs no connection.

## Stack and requirements

| | iPhone and iPad | Android |
|---|---|---|
| Status | 3.0.1 on the [App Store](https://apps.apple.com/app/id6753147230) since 21 December 2026 | 1.0.0 built and signed, not submitted to Google Play |
| Requires | iOS 26 or iPadOS 26 | Android 9, 64-bit ARM |
| Size | 37.7 MB | 18.0 MB |
| Interface | 10 languages | 5 languages |

The iOS column is the App Store listing as read on 23 December 2026. That listing also covers macOS 26 on Apple silicon and visionOS 26. The Android column is the app's release ledger of the same day: the release APK ran on emulators from API 28 to API 36, phone and tablet, and has not run on a physical phone yet.

Android ships in English, French, German, Spanish and Simplified Chinese. iOS adds Dutch, Italian, Japanese, Korean and Portuguese.

### How inference runs

**iPhone and iPad.** Two engines implement one protocol, `InferenceEngine`: conversation turns go in, tokens come back as an async stream, and each engine is an actor.

- Apple Intelligence, through the Foundation Models framework. The model is part of the system and the app downloads nothing.
- Open models, with MLX (`mlx-swift`, `mlx-swift-lm`). A model is a folder from the `mlx-community` organisation on Hugging Face: 4-bit weights in `safetensors`, JSON configuration and a chat template. The app checks every file against the size and hash Hugging Face publishes.

**Android.** One engine, llama.cpp, built with the NDK from a pinned submodule and called through JNI behind the same kind of contract.

- Models are single GGUF files: `Q4_K_M` for 16 of them, the `Q4_0` quantization-aware builds for Gemma 4 E2B and E4B. A download resumes after an interruption or a killed process, and its SHA-256 is compared with the catalogue.
- The native library is built twice, for ARMv8.0 and for ARMv8.2 with `dotprod` and `fp16`. The app picks one at load time from `/proc/cpuinfo`.
- Weights larger than three quarters of the device memory are refused before the file is read.
- No photo input in 1.0.0.

### Architecture

iOS: Swift 6, SwiftUI, SwiftData, MLX Swift, Foundation Models, App Intents and WidgetKit. An Xcode project generated from `project.yml`, with its code in Swift packages.

```
App/                    entry point, wiring, bundled catalogue, String Catalog, legal texts
  Intents/              Shortcuts and Siri: ask, summarise, rewrite, translate, start a chat
  Voice/                microphone input and the system speech recogniser
Packages/
  OnDeviceAIKit/
    Inference           engine contract: turns in, a stream of events out, one failure type
    AppleIntelligence   engine over Foundation Models
    ChatSession         one conversation with one engine: send, stop, edit, regenerate
    ModelCatalog        decodes and validates the catalogue, decides what fits a device
    ModelStore          state of each model on the device, behind a downloader protocol
    Conversations       SwiftData models and stores, title rule, search
    Masking             hides names, numbers and addresses in a text before it is shared
    TextTasks           the summarise, rewrite and translate tasks
    Surfaces            what widgets, Spotlight and share links may reach
    AppUI               SwiftUI screens, design system, hand-drawn glyphs
  MLXInference/         MLX engine and Hugging Face downloader
  EngineProbe/          command-line tool that runs either engine on a Mac, benchmarks
Widgets/                Home Screen, Lock Screen, Control Center
ShareExtension/         share sheet: summarise or ask about a page, a PDF, a text
```

Android: Kotlin, Jetpack Compose, Room, WorkManager and llama.cpp through JNI. A Gradle build of ten modules.

```
app/                    Compose screens, navigation, wiring
  ui/                   chat, models, history, settings, theme
  downloads/            transfers run by WorkManager as a foreground service
inference/              engine contract, context window, reasoning splitter (pure Kotlin)
catalog/                parses and validates the bundled catalogue
modelstore/             GGUF downloads with resume and retry, free space and SHA-256 checks
conversations/          Room database, title rule, search
chatsession/            one conversation with one engine: streaming, stop, edit, regenerate
safety/                 on-device filter on questions and answers (pure Kotlin)
answerreport/           the report a person sends about an answer (pure Kotlin)
engine-llama/           llama.cpp behind the engine contract, through JNI
  armv82/               second native build, with dotprod and fp16
```

## Run

The app installs from the [App Store](https://apps.apple.com/app/id6753147230). The checks of this repository:

```sh
python3 scripts/validate-catalog.py
swift test --package-path Packages/OnDeviceAICore
swift test --package-path examples/swift
(cd examples/kotlin && ./gradlew test)
```

## Result

### Model catalogue

18 open models in 7 families. Download size and memory needed are those of the iOS app, where each model is a 4-bit MLX conversion. The check is the number of questions passed out of 30. Figures measured on 13 December 2026 on a Mac with an Apple M5 Max chip, not on a phone.

| Family | Models | Download | Memory | Check |
|---|---|---|---|---|
| LFM,&nbsp;Liquid&nbsp;AI | LFM2&nbsp;350M, LFM2.5&nbsp;1.2B | 204&nbsp;MB, 663&nbsp;MB | 2&nbsp;GB | 18,&nbsp;26 |
| Qwen,&nbsp;Alibaba | Qwen3.5&nbsp;0.8B, Qwen2.5&nbsp;Coder&nbsp;1.5B, Qwen3&nbsp;1.7B, Qwen3.5&nbsp;2B | 652&nbsp;MB&nbsp;to&nbsp;1.75&nbsp;GB | 3.25&nbsp;GB | 20&nbsp;to&nbsp;25 |
| Qwen,&nbsp;Alibaba | Qwen3-VL&nbsp;2B, Qwen3&nbsp;4B, Qwen3.5&nbsp;4B | 1.80&nbsp;to&nbsp;3.06&nbsp;GB | 6.25&nbsp;GB | 25&nbsp;to&nbsp;29 |
| Llama,&nbsp;Meta | Llama&nbsp;3.2&nbsp;1B, Llama&nbsp;3.2&nbsp;3B | 713&nbsp;MB, 1.82&nbsp;GB | 3.25&nbsp;GB, 6.25&nbsp;GB | 23,&nbsp;29 |
| Granite,&nbsp;IBM | Granite&nbsp;4.0&nbsp;1B, Granite&nbsp;4.1&nbsp;3B | 927&nbsp;MB, 2.13&nbsp;GB | 3.25&nbsp;GB, 6.25&nbsp;GB | 26,&nbsp;28 |
| Gemma,&nbsp;Google | Gemma&nbsp;3n&nbsp;E2B, Gemma&nbsp;4&nbsp;E2B, Gemma&nbsp;4&nbsp;E4B | 2.54&nbsp;to&nbsp;5.18&nbsp;GB | 6.25&nbsp;GB | 27&nbsp;to&nbsp;29 |
| SmolLM,&nbsp;Hugging&nbsp;Face | SmolLM3&nbsp;3B | 1.75&nbsp;GB | 6.25&nbsp;GB | 28 |
| Mistral,&nbsp;Mistral&nbsp;AI | Ministral&nbsp;3&nbsp;3B | 2.78&nbsp;GB | 6.25&nbsp;GB | 28 |

The [full catalogue](https://ondevice.azcode.tech/en/models/) has one page per model with its licence, context window and Hugging Face repository. Android lists the same 18 models as GGUF files, from 229 MB to 5.15 GB (Hugging Face API, 22 December 2026).

### What is measured

- **Answers.** Each model answers the same 30 questions: 10 facts, 10 reasoning problems, 10 questions in French. A question is passed when the reply contains an accepted answer. The 18 models score from 18 to 29 (13 December 2026, Apple M5 Max, mlx-swift-lm 3.33.0). The score moves by a point or two between runs. The questions are in [`data/quality-questions.json`](data/quality-questions.json).
- **Memory.** The memory a model needs is a rule tested on a Mac, not a measurement on a phone: each model runs against the limit iOS sets for one app at 3, 4, 6, 8 and 12 GB, and the app offers it from the smallest size where every test stayed 10% under that limit.
- **Devices.** The app runs on 21 iPhone models. Those with 8 or 12 GB fit 18 of 18 models, those with 6 GB (iPhone 15, iPhone 15 Plus and the iPhone 14 line) fit 8 of 18. Apple publishes no memory figure, so [the table](https://ondevice.azcode.tech/en/guides-iphone-ram/) cites where each one comes from (read on 11 December 2026).
- **Speed.** On the M5 Max the models write from 62.2 to 547.2 tokens per second (13 December 2026). Speed on a Mac does not predict speed on a phone. The site gives a phone speed only for three chips, A20 Pro, A19 Pro and A18 Pro, where a measurement on a named device supports it.
- **Android engine.** On 20 questions in English and French, Qwen3.5 0.8B with reasoning answers 88% right through the app's JNI build, against 92% for `llama-server` on the same llama.cpp (23 December 2026, on a Mac, 120 answers each).
- **Tests.** iOS: 715 unit tests in the main package, 118 in the MLX package, a quick interface suite of 76 tests (20 December 2026). Android: 346 unit tests (23 December 2026).

## Limits

- The engines, the interface and the rest of both apps are not published.
- Neither app imports a model file of your own: both run only the models of their catalogue.

## Licence

The apps are closed source, all rights reserved. Open source software used by the apps: [LICENSES.md](LICENSES.md).

[Site](https://ondevice.azcode.tech/en/), [support](https://ondevice.azcode.tech/en/support/), [privacy policy](https://ondevice.azcode.tech/en/privacy/), [terms](https://ondevice.azcode.tech/en/terms/), [model licences](https://ondevice.azcode.tech/en/licenses/), [version history](https://ondevice.azcode.tech/en/whats-new/).

OnDeviceAI is developed by Simon Azoulay and published by [AZCODE](https://azcode.tech). Contact: s.azoulay@azcode.tech.
