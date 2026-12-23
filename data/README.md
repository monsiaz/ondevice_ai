# Model and device data

`catalog.json` is the file the app reads its model and device figures from. `quality-questions.json` holds the 30 questions of the quality check. This page says how each field was obtained so that it can be checked or redone. Everything below was read or measured on 2026-12-11.

The catalog published here is a snapshot of 2026-12-11, prepared for version 2.1 of the iOS app: 17 models. Version 3.0 added Qwen3-VL 2B and Gemma 4 E4B and withdrew Gemma 3n E4B. The 18 models of the app today, with their current figures, are on [ondevice.azcode.tech](https://ondevice.azcode.tech/en/models/). `catalog.sources.md` is the working note kept next to the catalog in the app: it also lists the models that were tested and left out.

Check the files with `python3 scripts/validate-catalog.py` from the root of the repository.

## Models

- `id`: the Hugging Face repository the files are downloaded from.
- `downloadBytes`: sum of the `*.safetensors`, `*.json` and `*.jinja` files of the repository, the files the app downloads, from `https://huggingface.co/api/models/<id>?blobs=true`. Never an estimate.
- `contextTokens`: `max_position_embeddings` of the repository's `config.json` (of its `text_config` for Gemma).
- `quantization`: `quantization.bits` of the same file.
- `license`: the `license` field of the publisher's own model card, not of the MLX conversion (the conversion of Gemma 3 4B carries a wrong tag). `terms` is `conditional` when the text restricts use: Llama 3.2 Community License (acceptable use policy, attribution), Gemma Terms of Use (prohibited use policy), LFM Open License v1.0 (commercial use only under 10 million US dollars of annual revenue). Gemma 4 is Apache 2.0 according to https://ai.google.dev/gemma/docs/gemma_4_license. Phi-4 mini is MIT, Ministral 3 and Granite are Apache 2.0.
- `languages`: the `language` list of the publisher's model card. Empty when the card has none; nothing is inferred.
- `summaryKey`: the key of the model's one-line description in the app's translations. The text is not in this repository.
- `benchmark`: measured with a command-line build of the app's engine on one MacBook Pro (Apple M5 Max, 48 GB), macOS 26.5, mlx-swift-lm 3.33.0, release build, reply style "precise".
  - `tokensPerSecond` is the median of three generations of the same 150-word answer.
  - `peakMemoryBytes` is the peak physical footprint of the process. It includes what the engine does when it loads a model: it runs a prompt of about 600 tokens to measure the cost of context, and on the Mac it keeps up to 256 MB of recycled buffers.
  - `qualityPassed` and `qualityTotal`: the 30 questions of `quality-questions.json` (10 facts, 10 reasoning, 10 French). A question is passed when the reply contains an accepted answer as a whole word. The check ranks models roughly; it is not a benchmark of record.
  - The Mac ran other jobs during the day and that moves the speed a lot (SmolLM3 3B gave 65 tokens per second in one run and 191 in another), so each model was benchmarked at least three times and the run with the highest median speed was kept. The quality score moves by a point or two between runs.
- `minimumMemoryBytes`: 1.75 times `peakMemoryBytes`, rounded up to half a gibibyte, then raised when it would sit within a tenth below a device memory size. It is a rule, not a measurement on a phone.
- `strengths`: `general` and `code` are set by hand from the publisher's description. `reasoning` is added at 9 of 10 reasoning questions, `multilingual` when the publisher lists at least five languages and the model passes 8 of 10 French questions, `fast` for the lightest third of the catalog by download size. In the published iPhone runs, time per token follows the size of the weights, which speed on the Mac does not (see "Speed figures per device").
- `languageWeightBytes` and `publishedSpeeds`: see "Speed figures per device".

A model is listed when it passes the benchmark without garbage, without thinking text in its replies and within four minutes, when its licence allows linking to it from an app, and when no other listed model of the same family and size does the same job better.

## Devices

- iPhone list and chips: https://www.apple.com/iphone/compare/ and https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models. iPhone Duo: https://support.apple.com/en-us/148588.
- iPhone memory: the Wikipedia infobox of each model and https://en.wikipedia.org/wiki/List_of_iPhone_models. Xcode-based confirmations: https://www.macrumors.com/2025/09/09/iphone-17-pro-iphone-air-ram-amounts/, https://www.macrumors.com/2026/03/05/iphone-17e-has-8gb-of-ram/, https://www.macrumors.com/2026/09/10/iphone-18-pro-max-battery-capacities-ram/. Apple publishes no memory figure. iPhone Duo's 12 GB comes from https://www.ifixit.com/Device/iPhone_Duo and everymac.com, not from a teardown of the memory chip.
- iPad list: iPadOS 26 compatibility, https://support.apple.com/en-us/123706, plus the two iPads released since (iPad Air M4, iPad mini A20 Pro). Chips and memory: https://en.wikipedia.org/wiki/List_of_iPad_models. An entry such as "iPad Pro (M4)" covers both screen sizes and lists the memory of the base storage; the 1 TB and 2 TB versions of the iPad Pro have more.
- `appleIntelligence`: https://support.apple.com/en-us/121115 ("iPhone Duo, iPhone 16 models or later, iPhone 15 Pro, iPhone 15 Pro Max, iPhone Air, iPad mini (A17 Pro and A20 Pro), iPad models with M1 or later").
- `identifiers`: `xcrun simctl list devicetypes` of Xcode 26.6 and https://gist.github.com/adamawolf/3048717; iPhone19,2 and iPhone19,3 from https://theapplewiki.com/wiki/iPhone19,2 and https://theapplewiki.com/wiki/iPhone19,3. Devices whose identifier could not be confirmed (iPhone Duo, iPad mini A20 Pro, Wi-Fi iPad Pro M5) have none.
- The chip name hides differences the estimate ignores: the A19 Pro of iPhone Air and the A19 of iPhone 17e have one GPU core less than their namesakes. The A16 of the iPad (A16) is listed apart from the A16 Bionic for that reason.

## Speed figures per device

The catalog carries two kinds of speed for phones and tablets: a figure measured by someone else on a named device (`models[].publishedSpeeds`, with its source URL) and an estimate per chip (`chips[].speed`). A chip or a model without enough data has neither.

- Published points: each figure was recorded with its device, chip, model, quantisation, runtime, URL and day of reading. The sources are listed in `speedSources`. A point is either used to fit a line, held out to check a line, or only recorded because it comes from another runtime or another protocol.
- What predicts phone speed: the bytes of weights read for each token. `languageWeightBytes` is the sum of the tensors of the model, read from the safetensors header of every file of its Hugging Face repository, leaving out image and audio encoders and the per-layer embedding tables of Gemma 3n and Gemma 4 (a token reads one row, not the table). For Gemma 4 E2B that is 1.28 GB of a 3.58 GB download.
- Fit: per chip, milliseconds per token = intercept + slope x gigabytes of language weights, least squares, on the MLX 4-bit points of that chip (at least five). A fixed time cannot be negative, so when the free fit gives a negative intercept the line goes through the origin. That constraint was chosen after seeing that the free fit of the A19 Pro (intercept -1.1 ms) missed Qwen3 0.6B by 52 % when left out.
- Guard for a fitted chip (`basis: measured`): every point, left out of the fit in turn, is predicted within 25 %, and so is every held-out point of that chip. Guard for a scaled chip (`basis: extrapolated`): the A19 Pro line times the ratio of Geekbench 6 Metal scores must predict every held-out MLX point of that chip within 30 %, and there must be at least one. A chip that fails gets no `speed`.
- An estimate is given only for models between the smallest fitted model (0.34 GB, `smallestWeightBytes`) and 1.25 times the largest (`largestWeightBytes`): below, the fixed time per token is unknown. LFM2 350M (0.20 GB) therefore has no estimate on any chip.

Result:

- A19 Pro, fitted on 12 points (iPhone 17 Pro): 15.72 ms per GB, intercept 0. Left-out errors from -18 % (Gemma 3 1B) to +8 % (SmolLM3 3B). Held-out Qwen3.5 2B (cold run, 61.2 tokens per second): predicted 60.0, -2 %.
- A20 Pro, fitted on 6 points (iPhone 18 Pro): 1.30 ms + 9.46 ms per GB. Left-out errors from -7 % to +5 %. One measurement by the developer (Qwen3 1.7B, 85.1 tokens per second, iPhone model not confirmed) is held out: predicted 95.6, +12 %.
- A18 Pro, scaled from the A19 Pro by 41569 / 27085 = 1.53: one held-out point (iPhone 16 Pro, Qwen3.5 0.8B, 103 tokens per second), predicted 97.8, -5 %. One point from one blog post is thin.
- Every other chip: no estimate. A19, A18, A17 Pro, A16 Bionic, A16, A15 Bionic and older, M1 to M5: no usable MLX measurement on a named device was found.

Limits:

- Speeds on the Mac do not predict speeds on a phone. A fit made from the Mac figures had a worst error of 77 % and was dropped.
- Other public figures were read and not used for a line because they come from another runtime (llama.cpp, LiteRT-LM, ExecuTorch) or another protocol whose results cannot be put on the same line.
- The estimate is shown for every device with the chip, although the A19 Pro line was measured on iPhone 17 Pro and the A19 Pro of iPhone Air has one GPU core less.
- Geekbench 6 Metal scores (https://browser.geekbench.com/metal-benchmarks) were read once on 2026-12-11. The A20 Pro has no recorded score.
