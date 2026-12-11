# Engineering notes

How the application is built, at the level of principles. The code of the engines, of the interface and of the features described here is closed source, except where a module of [`Packages/OnDeviceAICore`](../Packages/OnDeviceAICore) is named. Figures carry the day they were measured. Most of what follows describes the development branch of the upcoming version 2.1.

## Two engines behind one contract

The app has two ways to produce an answer: the model Apple builds into the system, and open models run locally with MLX. The rest of the app does not know which one is running. Both implement one small contract: they receive the turns of a conversation and return a stream of events, text as it is generated and then an end event, and every error is mapped to one failure type with a handful of cases (model unavailable, context window exceeded, refusal, unsupported language, engine error).

That contract is the `Inference` module of the published package. Because the contract is small, the chat logic is tested with scripted engines and never needs a model.

When the selected engine stops being usable, for example after its model is deleted, a single rule picks the replacement. It is published and tested in the same module.

## Model selection that knows the device

Every figure about a model comes from one catalog file, [`data/catalog.json`](../data/catalog.json): the size of the download read from the Hugging Face API, the licence from the publisher's card, a speed and a peak memory measured on one machine, a score on 30 questions. Nothing is estimated where it can be read.

The memory a model needs is derived from its measured peak with a fixed headroom, and the catalog is rejected at decoding when a rule is broken. A requirement may not sit just under a common device memory size, because a device reports a little less than its nominal memory. The decoding, the rules and the eligibility decision are the `ModelCatalog` module of the published package, and one of its tests decodes the catalog published in this repository.

Speed on a phone is shown only when it stands on something: a measurement published for that device, or an estimate for a chip whose line predicts held-out measurements within a stated margin. A chip without enough data shows nothing. [`data/README.md`](../data/README.md) gives the method and its limits.

## Downloads that resume and are checked

A model weighs from 0.2 to 3.9 GB. A download continues while the app is in the background, resumes after an interruption, and every file is checked against the size and hash published by Hugging Face.

What the user sees is a state machine: not downloaded, downloading, paused, downloaded, failed, not enough space. It is written against a downloader protocol, so its rules are tested with a fake downloader and no network. The state machine and its tests are the `ModelStore` module of the published package. The downloader itself is closed source.

## Replies rendered while they stream

An answer arrives a few characters at a time and may contain tables, lists and code blocks. The app lays it out as it arrives. The renderer has its own tests, including tests for input that arrives in pieces and for hostile input. It is closed source.

## Conversations

Conversations and saved prompts are stored on the device with SwiftData. Saving a conversation keeps the stored messages that did not change and replaces the rest, and a conversation takes its title from its first user message. The models, the stores and the title rule are the `Conversations` module of the published package.

## Ten languages and a completeness check

The interface strings live in one String Catalog. A script fails the build when a key lacks a translation in one language, when placeholders differ between languages, or when the catalog and the sources disagree. On 2026-12-11 it reported 295 keys complete in ten languages: English, French, Spanish, German, Simplified Chinese, Italian, Brazilian Portuguese, Japanese, Korean and Dutch. Version 2.0 ships the first four. The script is published as [`scripts/check-strings.py`](../scripts/check-strings.py); see [String Catalog completeness check](string-catalog-check.md).

## Tests

Measured on 2026-12-11 on the development branch:

- The application's main Swift package: 413 tests in 48 suites, all passing (`swift test`, Swift 6.3.3, macOS 26). The tests of the MLX engine package are not in that count.
- The package published in this repository: 123 tests in 11 suites, all passing, run by a workflow on every pull request.

## What is not published

The two engines, memory management of the local engine, the handling of long conversations, the system prompt and the prompts of the Shortcuts actions, the interface and its design system, the Markdown renderer, attachment reading, the downloader, and the build, signing and release tooling.
