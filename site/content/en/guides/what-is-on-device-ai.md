slug: what-is-on-device-ai
title: What is on-device AI? | OnDeviceAI
h1: On-device AI, explained with an iPhone
description: On-device AI means the model runs on your phone instead of a server. What changes for privacy, for offline use and for the quality of the answers.
updated: 2026-12-11
related: guides/ai-without-internet, guides/run-llm-on-iphone, glossary, features/privacy-by-design
---
On-device AI is a model that runs on the device you are holding. The calculation that produces the answer happens on the phone's own chip, not in a data centre.

The opposite is usually called cloud AI: your text is sent to a server, the model runs there, and the answer comes back over the network.

## What happens when you ask a question

Take a chat assistant on an iPhone.

With a cloud assistant, your message leaves the phone. A company's servers receive it, run a very large model, and return the answer. The company can keep the message, depending on its terms.

With an on-device assistant, the model is a file stored on the phone. Your message is turned into tokens, the chip computes the next token, then the next, and the answer appears. Nothing is sent, because there is nowhere to send it.

## What it changes

**Privacy.** What you write stays where you wrote it. This is a property of the design, not a promise in a policy. OnDeviceAI has no server and no account, so there is no place where your conversations could be collected. See [what stays on your iPhone](page:features/privacy-by-design).

**Offline use.** No network is needed to answer. The assistant works on a plane. See [AI without internet](page:guides/ai-without-internet).

**Cost.** Nobody pays for servers, so there is no subscription to cover them. OnDeviceAI is free.

## What it costs you

**Smaller models.** A phone has a few gigabytes of memory to share between the system, your apps and the model. The models that fit are far smaller than those in data centres. They handle everyday writing and explaining. They are weaker on long reasoning and on rare facts, and they make mistakes.

**Your storage and your battery.** The model takes space, and running it is work for the chip.

**No fresh information.** A model on the device knows its training text. It does not browse.

**Limits set by the device.** Which models you can run depends on your memory. The guide to [iPhone memory](page:guides/iphone-ram) lists it model by model.

## Two kinds of on-device model on an iPhone

**The one Apple built in.** Apple Intelligence includes a language model that is part of the system on [supported devices](page:guides/apple-intelligence-supported-devices). Apps can ask it for a reply. OnDeviceAI does this when you choose Apple Intelligence, and there is nothing to download.

**Open models you download.** Publishers such as Meta, Alibaba, Google and Hugging Face release models whose files anyone can download. OnDeviceAI offers {{models_live}} of them and runs them with MLX, Apple's framework for machine learning on Apple silicon. The [model catalogue](page:models) gives each one's size, memory and licence.

## How to tell if an app is really on-device

A simple test: download what the app asks for, turn on Airplane Mode, and ask a question. If it answers, the model is on the device.

Then look at what the app asks of you. An account, or a privacy label that lists collected data, means something is going to a server, even if it is not your conversations.

?? Is on-device AI less capable than an online assistant?
The models are smaller, so yes for hard questions. For rephrasing, summarising and explaining, a small model is often enough. Try your own questions to judge.

?? Is on-device AI safe from mistakes?
No. Where the model runs changes who can see your text. It does not change the fact that language models can be wrong.

?? What do the technical words mean?
The [glossary](page:glossary) defines the terms used on this site, from token to quantization.
