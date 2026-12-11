slug: model-library
title: Model library: what your iPhone can run | OnDeviceAI
h1: Pick a model that fits your device
description: OnDeviceAI {{live_version}} offers {{models_live}} open models, shows the size of each download first and flags the ones that need more memory than your iPhone has.
updated: 2026-12-11
related: features/apple-intelligence, features/offline, guides/best-llm-for-iphone, guides/run-llm-on-iphone
---
An open model is a file of a few hundred megabytes to a few gigabytes. Whether it runs well depends on one thing above all: the memory of your iPhone. The Models screen of the app is built around that question.

## What the screen tells you

- The download size of each model, before you download it.
- Which models need more memory than your device has. The app flags them instead of letting you find out the hard way.
- The model it recommends for your device.

## The models of version {{live_version}}

Version {{live_version}} offers {{models_live}} models: {{live_models_list}}. Downloads go from {{smallest_live_download}} to {{largest_live_download}}.

{{table:live_models}}

Each one comes from its publisher's page on Hugging Face and keeps its own licence. The [models section](page:models) of this site has a page per model, with its size, the memory it needs, its licence and the devices that run it.

## Download, use, delete

1. Open the model menu on the chat screen and choose Manage models.
2. Tap Download next to a model. You can cancel while it runs.
3. When it is finished, tap Use.

You can keep several models and switch between them, or delete one to get the storage back. A deleted model can be downloaded again later.

## How to choose

Smaller models answer faster and fit older devices; larger ones make fewer mistakes on questions that need reasoning. If you are not sure, take the one the app recommends. The guide [Which model should you download?](page:guides/best-llm-for-iphone) compares them with the figures of our catalog.

## The limit

The list is ours: the app runs the models of its catalog, not any file found on the internet. And the memory a model needs is a rule we computed from measurements on a Mac, with a margin, not a test on each iPhone. A model listed as fitting should run; on a device right at the limit it may still be slow or stop when other apps hold memory.

> Model figures were measured on {{benchmark_day}}. The method is described in the [data folder of the repository](https://github.com/monsiaz/ondevice_ai/blob/main/data/README.md).
