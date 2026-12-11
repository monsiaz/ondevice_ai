slug: apple-intelligence-alternative
title: No Apple Intelligence on your iPhone? What to use | OnDeviceAI
h1: A private assistant on an iPhone without Apple Intelligence
description: An iPhone 15 or iPhone 14 has no Apple Intelligence, but it can run an open language model on the device. What fits, and what to expect from it.
updated: 2026-12-11
related: guides/apple-intelligence-supported-devices, devices/iphone-15-and-14, guides/run-llm-on-iphone, models
---
Your iPhone is not on Apple's list, or Apple Intelligence is not offered to you. You can still have an assistant that runs on the phone itself. It will not be Apple's model. It will be an open model that you download once.

## First, check why

There are two different situations.

- **The device is not supported.** The iPhone 15, iPhone 15 Plus and every iPhone 14 are in this case. So are several iPads. The [list of supported devices](page:guides/apple-intelligence-supported-devices) settles it.
- **The device is supported, but the feature is not available to you.** Apple decides in which languages and regions Apple Intelligence is offered, and that changes over time. We have no reliable copy of those conditions, so we do not list them here. [Apple's page](https://support.apple.com/en-us/121115) is the reference.

In both situations, what follows works the same way.

## What you can run instead

OnDeviceAI offers {{models_live}} open models: {{live_models_list}}. You download one from Hugging Face, and the app runs it on the iPhone with MLX. After the download, it works without a connection, and it has no account.

What fits depends on memory. An iPhone 15 or iPhone 14 has less of it than the models on Apple's list, so it runs the lighter models:

- [Llama 3.2 1B](page:models/llama-3-2-1b): a {{size:llama-3-2-1b}} download, needs {{memory:llama-3-2-1b}} of memory.
- [Qwen3 1.7B](page:models/qwen3-1-7b): a {{size:qwen3-1-7b}} download, needs {{memory:qwen3-1-7b}}.
- [SmolLM3 3B](page:models/smollm3-3b): a {{size:smollm3-3b}} download, needs {{memory:smollm3-3b}}.

The page for [iPhone 15 and iPhone 14](page:devices/iphone-15-and-14) gives the full list of what fits. In the app you do not have to work it out: the Models screen flags the models that need more memory than your device has and points out the one it recommends.

## What it does, and what it does not

It is a chat assistant. You ask, it answers, and the conversation is kept on the phone so you can find it again with search. It explains, summarises, rewrites and translates text you give it. You can set its tone with custom instructions.

It does not replace Apple Intelligence as a whole. Apple Intelligence is built into the system and its apps. OnDeviceAI is one app with one job: a private conversation with a model. It does not act inside your other apps.

The models are also smaller than those behind online assistants, and they can be wrong. Check what matters.

## On a supported device, you can have both

If your iPhone supports Apple Intelligence and it is turned on, OnDeviceAI can use Apple's built-in model, and you can still download an open model next to it and switch between the two from the model menu. See the [Apple Intelligence page](page:features/apple-intelligence).

?? Can an iPhone 14 really run a language model?
Yes, the lighter ones in the catalogue. The [device page](page:devices/iphone-15-and-14) lists them. We have no speed measurement for these iPhones, so we give none.

?? Does it need an Apple Account or any sign-in?
No. The app has no account, no analytics and no server. See [what stays on your iPhone](page:features/privacy-by-design).

?? Is it free?
Yes. The app is free, and so are the model downloads. Each model keeps its publisher's licence.
