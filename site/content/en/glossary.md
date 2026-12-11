slug: glossary
title: Local AI glossary: LLM, MLX, quantization, tokens | OnDeviceAI
h1: The words of on-device AI
description: Twelve terms you meet when you run a language model on an iPhone, from LLM and MLX to context window and conditional licence, each explained in a few lines.
updated: 2026-12-11
related: guides/what-is-on-device-ai, guides/mlx-and-gguf, guides/model-licenses
---
Short definitions, written for someone who wants to use a model on a phone, not train one. Each entry points to the page that shows the idea at work.

## LLM

A large language model is a program that writes text by predicting the next piece of a sentence, over and over. It has read a great deal of text during training and stores what it learned as numbers called weights. The guide [Run a language model on your iPhone](page:guides/run-llm-on-iphone) shows how to get one going.

## On-device AI

A model that runs on your own device instead of on a company's servers. Your question never leaves the phone, and the answer needs no connection. See [On-device AI, explained with an iPhone](page:guides/what-is-on-device-ai).

## MLX

Apple's open source framework for running machine learning models on Apple silicon. OnDeviceAI uses it to run the open models you download. More in [MLX and GGUF on iPhone](page:guides/mlx-and-gguf).

## GGUF

A file format for model weights, used by the llama.cpp project and the apps built on it. OnDeviceAI does not use it: the models of its catalog are MLX conversions. The [same guide](page:guides/mlx-and-gguf) sets the two side by side.

## 4-bit quantization

Storing each weight of a model with fewer bits than it was trained with, here four. The file gets much smaller and fits in a phone's memory, at the price of a small loss of precision. Every model in the [catalog](page:models) is a 4-bit version.

## Tokens per second

A token is a piece of a word, and models write one token at a time. Tokens per second is how fast the text appears. Each [model page](page:models) gives the speeds we have a source for and says where they come from.

## Context window

The amount of text a model can take into account at once: your messages, its answers and your instructions together. It is counted in tokens, {{context:qwen3-1-7b}} for Qwen3 1.7B for example. When a conversation goes past it, the app asks you to start a new chat.

## Unified memory

On an iPhone, the processor and the graphics chip share one pool of memory, and the model has to fit in it next to the system and your other apps. That is why memory decides which models a device can run: Llama 3.2 1B needs {{memory:llama-3-2-1b}}. The guide [iPhone memory, model by model](page:guides/iphone-ram) lists what each iPhone has.

## Apple Intelligence

Apple's own set of AI functions, with a language model built into recent iPhones and iPads. OnDeviceAI can chat with that model, with nothing to download. See the [Apple Intelligence page](page:features/apple-intelligence) and the [list of supported devices](page:guides/apple-intelligence-supported-devices).

## Open weights

A model whose weights are published, so that anyone can download the file and run it on their own hardware. It does not always mean open source in the strict sense: the licence says what you may do. The [model library](page:features/model-library) only offers models with open weights.

## Conditional licence

A licence that lets you use a model but sets conditions, such as an acceptable use policy or a limit on commercial use. The Llama 3.2 Community License and the Gemma Terms of Use are of that kind; Apache 2.0 is not. [What the licence of a model lets you do](page:guides/model-licenses) goes through each of them.

## Model error

A language model can state something false in a confident tone, get a sum wrong or invent a reference. It is a property of the technique, not a bug of one app. Check anything important, and press and hold an answer in the app to report it. The [support page](page:support) says more.
