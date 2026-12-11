slug: run-llm-on-iphone
title: How to run an LLM on your iPhone | OnDeviceAI
h1: Run a language model on your iPhone, step by step
description: What you need to run a language model on an iPhone, and the steps in OnDeviceAI: pick a model that fits your memory, download it once, chat offline.
updated: 2026-12-11
related: guides/best-llm-for-iphone, guides/iphone-ram, features/model-library, devices/iphone
---
A language model is a large file of numbers and a program that reads it. Both can live on a phone. Once the file is on your iPhone, the questions you type and the answers you get never leave it.

This guide uses OnDeviceAI, version {{live_version}}. The app is free and has no account.

## What you need

- An iPhone or iPad running iOS 26 or iPadOS 26.
- Free storage for the model. The lightest model the app offers today is a {{smallest_live_download}} download, the largest {{largest_live_download}}.
- Enough memory. This is the real limit: a model has to fit in memory while it runs, next to the system. [How much memory each iPhone has](page:guides/iphone-ram) is listed in a separate guide.
- A connection for the download only. Wi-Fi is the sensible choice for files of this size.

## The short way: Apple Intelligence

If your device supports Apple Intelligence and it is turned on in the Settings app, there is nothing to download. Open OnDeviceAI and write. The app uses the model Apple built into the system. See the [list of supported devices](page:guides/apple-intelligence-supported-devices).

## The steps with an open model

1. Open OnDeviceAI and tap the model menu at the top of the chat screen.
2. Choose **Manage models**. The app lists {{models_live}} open models: {{live_models_list}}.
3. Read the download size next to each model. The app tells you when a model needs more memory than your device has, and points out the one it recommends for your device.
4. Tap **Download**. The files come from the model's page on Hugging Face.
5. When the download ends, tap **Use**.
6. Go back to the chat and send a message. The reply appears as the model writes it, and you can stop it part way.

From here on the model runs with MLX, Apple's machine learning framework for Apple silicon, and chatting needs no connection. You can check it: turn on Airplane Mode and ask again.

## Which model to start with

Start small. [Llama 3.2 1B](page:models/llama-3-2-1b) is a {{size:llama-3-2-1b}} download and asks for {{memory:llama-3-2-1b}} of memory, so it fits on every iPhone the app supports. If your device has room, a larger model such as [SmolLM3 3B](page:models/smollm3-3b) or [Llama 3.2 3B](page:models/llama-3-2-3b) answers better and more slowly. The guide to [choosing a model](page:guides/best-llm-for-iphone) goes through the criteria.

{{table:live_models}}

## What to expect

A model that fits in a phone is much smaller than the ones behind online assistants. It writes, summarises, rephrases and explains well enough for daily use. It also makes mistakes with confidence. Check anything that matters.

A conversation cannot grow forever. Each model reads a limited amount of text at once, its context window. When the app says the conversation is too long, start a new chat. The earlier one stays in History.

## Changing or removing a model

You can download several models and switch between them from the model menu. To free storage, delete a model from the same screen. You can download it again later.

?? Can every iPhone run a language model?
Every iPhone that runs iOS 26 can run at least the lightest models in the app. What changes with the device is how large a model fits in its memory. The [iPhone pages](page:devices/iphone) list what fits on each one.

?? Does it use mobile data?
Only while a model downloads, and only if you start the download without Wi-Fi. Chatting uses no data at all.

?? Is the answer sent anywhere?
No. The app has no server. The only network request it makes is the model download from Hugging Face. The [privacy policy](page:privacy) describes that request.
