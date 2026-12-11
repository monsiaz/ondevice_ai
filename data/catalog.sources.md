# Where the figures of catalog.json come from

Everything below was read or measured on 2026-12-11. `catalog.json` is the only place the app reads figures from;
this file says how each field was obtained so it can be redone.

## Models

- `downloadBytes`: sum of the `*.safetensors`, `*.json` and `*.jinja` files of the repository, the patterns
  `HubModelDownloader` downloads, from `https://huggingface.co/api/models/<id>?blobs=true`.
- `contextTokens`: `max_position_embeddings` of the repository's `config.json` (of its `text_config` for Gemma).
- `quantization`: `quantization.bits` of the same file.
- `license`: the `license` field of the publisher's own model card, not of the MLX conversion (the conversion of
  Gemma 3 4B carries a wrong tag). `terms` is `conditional` when the text restricts use: Llama 3.2 Community License
  (acceptable use policy, attribution), Gemma Terms of Use (prohibited use policy), LFM Open License v1.0 (commercial
  use only under 10 million US dollars of annual revenue). Gemma 4 is Apache 2.0 according to
  https://ai.google.dev/gemma/docs/gemma_4_license. Phi-4 mini is MIT, Ministral 3 and Granite are Apache 2.0.
- `languages`: the `language` list of the publisher's model card. Empty when the card has none; nothing is inferred.
- `benchmark`: `EngineProbe bench <id>`, raw output in `Packages/EngineProbe/Benchmarks/results/`. One MacBook Pro
  (Mac17,6, Apple M5 Max, 48 GB), macOS 26.5, mlx-swift-lm 3.33.0, release build, reply style "precise".
  `tokensPerSecond` is the median of three generations of the same 150-word answer. `peakMemoryBytes` is the peak
  physical footprint of the process. The quality check is the 30 questions of
  `Packages/EngineProbe/Sources/EngineProbe/Resources/quality-questions.json` (10 facts, 10 reasoning, 10 French),
  passed when the reply contains an accepted answer as a whole word. It ranks models roughly; it is not a benchmark
  of record. The Mac ran other jobs during the day and that moves the speed a lot (SmolLM3 3B gave 65 tokens/s in
  one run and 191 in another), so each catalog model was benchmarked at least three times and the run with the
  highest median speed was kept. The score moves by a point or two between runs.
  `peakMemoryBytes` includes what the engine does when it loads a model: it runs a prompt of about 600 tokens to
  measure the cost of context, and on the Mac it keeps up to 256 MB of recycled buffers. Results measured before
  that calibration existed were 0.1 to 1.5 GiB lower; they were all replaced.
- `minimumMemoryBytes`: 1.75 times `peakMemoryBytes`, rounded up to half a gibibyte, then raised when it would sit
  within a tenth below a device memory size. It is a rule, not a measurement on a phone.
- `strengths`: `general` and `code` are set by hand from the publisher's description. `refresh_catalog.py` adds
  `reasoning` at 9 of 10 reasoning questions, `multilingual` when the publisher lists at least five languages and the
  model passes 8 of 10 French questions, `fast` for the lightest third of the catalog by download size: in the published iPhone runs, time per token
  follows the size of the weights, which speed on the Mac does not (see "Speed figures per device").

`Packages/EngineProbe/Benchmarks/refresh_catalog.py` copies the results into the catalog and recomputes the derived
fields.

## Which models are listed

A model is listed when it passes `EngineProbe bench` without garbage, without thinking text in its replies and
within four minutes, when its license allows linking to it from a paid or free app, and when no other listed model of
the same family and size does the same job better. Left out on 2026-12-11, raw results kept in `results/`:

- LFM3 1.7B: writes its reasoning and a closing `</think>` into 2 or 3 of 30 replies; its score moved between 24 and
  28 over three runs.
- Hermes 3 Llama 3.2 3B: 17 of 30, some replies are runs of spaces and line breaks.
- DeepSeek R1 Distill Qwen 1.5B: 17 of 30, 1 of 10 in French, an empty reply.
- EXAONE 4.0 1.2B: 15 of 30, and the publisher's card carries its own `exaone` license, not read in full.
- Qwen3 4B Instruct 2507: same family and size as Qwen3 4B, which version 2.0 already offered.
- LFM2 2.6B and LFM2 1.2B: the LFM2.5 model of the same size is listed. Granite 4.0 H 1B: Granite 4.0 1B is listed.
  Qwen2.5 1.5B: same size class as Qwen3 1.7B, and the Coder model already stands for Qwen2.5.
- Qwen3 0.6B (19 of 30), LFM2.5 350M (17), MiniCPM5 1B (15), SmolLM2 360M (16, not a 4-bit conversion),
  Dolphin 3.0 Llama 3.2 1B (22, a variant of Llama 3.2 1B): weaker than a listed model of the same size.

## Devices

- iPhone list and chips: https://www.apple.com/iphone/compare/ and
  https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models.
  iPhone Duo: https://support.apple.com/en-us/148588.
- iPhone memory: Wikipedia infobox of each model (IPhone_14, IPhone_14_Pro, IPhone_15, IPhone_15_Pro, IPhone_16,
  IPhone_16_Pro, IPhone_16e, IPhone_17, IPhone_17_Pro, IPhone_Air, IPhone_17e, IPhone_18_Pro, IPhone_Duo) and
  https://en.wikipedia.org/wiki/List_of_iPhone_models. Xcode-based confirmations:
  https://www.macrumors.com/2025/09/09/iphone-17-pro-iphone-air-ram-amounts/,
  https://www.macrumors.com/2026/03/05/iphone-17e-has-8gb-of-ram/,
  https://www.macrumors.com/2026/09/10/iphone-18-pro-max-battery-capacities-ram/.
  Apple publishes no memory figure. iPhone Duo's 12 GB comes from https://www.ifixit.com/Device/iPhone_Duo and
  everymac.com, not from a teardown of the memory chip.
- iPad list: iPadOS 26 compatibility, https://support.apple.com/en-us/123706, plus the two iPads released since
  (iPad Air M4, iPad mini A20 Pro). Chips and memory: https://en.wikipedia.org/wiki/List_of_iPad_models. An entry
  such as "iPad Pro (M4)" covers both screen sizes and lists the memory of the base storage; the 1 TB and 2 TB
  versions of the iPad Pro have more.
- `appleIntelligence`: https://support.apple.com/en-us/121115 ("iPhone Duo, iPhone 16 models or later, iPhone 15
  Pro, iPhone 15 Pro Max, iPhone Air, iPad mini (A17 Pro and A20 Pro), iPad models with M1 or later").
- `identifiers`: `xcrun simctl list devicetypes` of Xcode 26.6 and https://gist.github.com/adamawolf/3048717;
  iPhone19,2 and iPhone19,3 from https://theapplewiki.com/wiki/iPhone19,2 and /iPhone19,3. Devices whose identifier
  could not be confirmed (iPhone Duo, iPad mini A20 Pro, Wi-Fi iPad Pro M5) have none, so the app cannot tell it is
  running on one and shows no estimate "for this device" there.
- The chip name hides differences the estimate ignores: the A19 Pro of iPhone Air and the A19 of iPhone 17e have one
  GPU core less than their namesakes. The A16 of the iPad (A16) is listed apart from the A16 Bionic for that reason.

## Speed figures per device

The app shows three kinds of speed and says which: measured on the user's own device (median of the last five
replies per model, kept in the app's preferences, never sent anywhere), measured by someone else on a named device
(`models[].publishedSpeeds`, with its source), and an estimate per chip (`chips[].speed`). A chip or a model
without enough data shows nothing. Everything below was read or computed on 2026-12-11.

- Published points: `Packages/EngineProbe/Benchmarks/published-speeds.json`, one entry per figure with device,
  chip, model, quantisation, runtime, URL and day of reading. `use` says what happens to it: `fit`, `held out`
  (checks a line, never fitted) or `recorded` (other runtime or other protocol, kept for comparison).
- What predicts phone speed: the bytes of weights read for each token. `language_weights.py` reads the safetensors
  header of every file of a repository from Hugging Face (`resolve/main/<file>` with a byte range: 8 bytes of header
  length, then the JSON header with the offsets of each tensor) and sums the tensors, leaving out image and audio
  encoders (`vision_tower`, `audio_tower`, `embed_vision`, `embed_audio`, `multi_modal_projector`) and the
  per-layer embedding tables of Gemma 3n and Gemma 4 (`embed_tokens_per_layer`: a token reads one row, not the
  table). Result in `language-weights.json`, copied to `models[].languageWeightBytes`. For Gemma 4 E2B that is
  1.28 GB of a 3.58 GB download.
- Fit: per chip, milliseconds per token = intercept + slope x gigabytes of language weights, least squares, on the
  MLX 4-bit points of that chip (at least five). A fixed time cannot be negative, so when the free fit gives a
  negative intercept the line goes through the origin. That constraint was chosen after seeing that the free fit
  of the A19 Pro (intercept -1.1 ms) missed Qwen3 0.6B by 52 % when left out.
- Guard for a fitted chip: every point, left out of the fit in turn, is predicted within 25 %, and so is every
  held-out point of that chip. Guard for a scaled chip: the A19 Pro line times the ratio of Geekbench 6 Metal
  scores must predict every held-out MLX point of that chip within 30 %, and there must be at least one.
  `refresh_catalog.py` prints every comparison and writes no `speed` for a chip that fails.
- An estimate is given only for models between the smallest fitted model (0.34 GB) and 1.25 times the largest:
  below, the fixed time per token is unknown. LFM2 350M (0.20 GB) therefore has no estimate on any chip.
- Result:
  - A19 Pro, fitted on 12 points (iPhone 17 Pro): 15.72 ms per GB, intercept 0. Left-out errors from -18 %
    (Gemma 3 1B) to +8 % (SmolLM3 3B). Held-out Qwen3.5 2B (cold run, 61.2): predicted 60.0, -2 %.
  - A20 Pro, fitted on 6 points (iPhone 18 Pro): 1.30 ms + 9.46 ms per GB. Left-out errors from -7 % to +5 %.
    The owner's measurement (Qwen3 1.7B, 85.1 tokens/s, iPhone model not confirmed) is held out: predicted 95.6,
    +12 %.
  - A18 Pro, scaled from the A19 Pro by 41569 / 27085 = 1.53: one held-out point (iPhone 16 Pro, Qwen3.5 0.8B,
    103 tokens/s), predicted 97.8, -5 %. One point from one blog post is thin.
  - Every other chip: no estimate. A19, A18, A17 Pro, A16 Bionic, A16, A15 Bionic and older, M1 to M4: no MLX
    measurement on a named device was found. M5: see Russet below.
- Sources that were read and not used for a line:
  - Russet (iPhone 17 Pro and iPad Pro M5, MLX 4-bit, prompt of about 279 tokens, 256 tokens generated): its
    iPhone 17 Pro figures are 40 to 65 % below edge-llm-bench for the same models (Qwen3 1.7B: 39.5 against 66.0;
    Qwen3 0.6B: 62.2 against 178.4). The two protocols cannot be put on one line. The M5 to A19 Pro ratio inside
    Russet (1.38 to 2.08 over six models) agrees with the Geekbench ratio (1.70) within 23 %, but the absolute
    M5 figures sit 33 to 82 % under the scaled line, so the M5 ships nothing. Which protocol is closer to this app
    is not settled: the owner's 85.1 tokens/s sides with edge-llm-bench if his iPhone is an iPhone 18 Pro.
  - llama.cpp discussion 4508 (TinyLlama, Phi-2, Mistral 7B at Q4_0 on A14 to A19): ratios between chips follow
    the Geekbench Metal ratios within 23 % (A18 with 6 GPU cores, A17, A16, A15 against A19 with 5 GPU cores), which
    supports the scaling, but it is another runtime and none of its rows is a chip with a fitted line, so it
    validates no estimate by itself.
  - edge-llm-bench llama.cpp rows (iPhone 17 Pro and 18 Pro): A20 Pro over A19 Pro is 1.36 to 1.65 across five
    models; with MLX it is 1.24 to 1.61 across three.
  - PocketPal AI leaderboard (https://huggingface.co/spaces/a-ghorbani/ai-phone-leaderboard): llama.cpp, group
    means without counts, most cells from one submission (Qwen3.5 2B: A19 41.7, A19 Pro 30.9). Not recorded.
  - Google's LiteRT-LM figures for Gemma 4 on iPhone 17 Pro, ExecuTorch figures for Llama 3.2: other runtimes.
    Liquid AI, Private LLM, Apple's research posts, mlx-swift issues: no figure for a named iPhone or iPad.
- Simulating a phone on the Mac was not attempted: macOS offers no faithful way to cap the bandwidth of unified
  memory or the GPU of Apple silicon, and the failed Mac fit (worst error 77 %) already showed that these small
  models are limited by something else on the Mac than on a phone.
- Chip names hide differences: the A19 Pro of iPhone Air has one GPU core less than that of iPhone 17 Pro, on
  which the A19 Pro line was measured; the estimate is shown for both.
- Geekbench 6 Metal scores (https://browser.geekbench.com/metal-benchmarks) are those recorded in
  `published-speeds.json` earlier on 2026-12-11; the page refused a second automated read, so they were not
  re-read and the A20 Pro has no recorded score.
