slug: mlx-and-gguf
title: MLX and GGUF on iPhone: two ways to run a model | OnDeviceAI
h1: Which model format runs on an iPhone?
description: MLX and GGUF are the two common ways to package an open language model for local use. What each one is, and which one OnDeviceAI uses.
updated: 2026-12-11
related: glossary, guides/run-llm-on-iphone, models, guides/model-licenses
---
Look for an open model on Hugging Face and you will find the same model published many times: by its author, then converted by others, with names ending in MLX, GGUF, 4bit or Q4. They are the same model in different packaging.

Two families matter on Apple devices. This guide explains them without taking sides, and says which one OnDeviceAI uses.

## A model is weights plus a runtime

A language model is a set of numbers, its weights, stored in files. To get an answer you need a program that loads those numbers and does the arithmetic. That program is the runtime.

A file format belongs to a runtime. You cannot hand a file made for one to the other.

## MLX

MLX is a machine learning framework published by Apple as open source and written for Apple silicon, the chips in recent iPhones, iPads and Macs. There are libraries built on it for running language models, including in Swift, the language of iOS apps.

A model prepared for MLX is a folder: the weights in `safetensors` files, a few JSON configuration files, and a chat template that says how a conversation is laid out for that model. On Hugging Face, the `mlx-community` organisation hosts many such conversions.

## GGUF

GGUF is the file format of llama.cpp, an open source runtime that works on many kinds of machine: Windows, Linux, Mac, Android, iPhone. A GGUF model is typically a single file that holds the weights and the information needed to use them. Many desktop tools for local models read it.

## Quantization, in both

In both families, phone-sized models are quantized: each weight is stored with fewer bits than in the original, which makes the file much smaller, at some cost in quality. Names such as `4bit` on the MLX side or `Q4` on the GGUF side refer to this. The [glossary](page:glossary) has a longer definition.

## What OnDeviceAI uses

OnDeviceAI runs open models with MLX. Every model in its [catalogue](page:models) is a 4-bit MLX conversion hosted on Hugging Face, and each model page links to the exact repository.

The app does not offer GGUF import. More precisely, it downloads only the models of its own catalogue. You cannot point it at an arbitrary file or repository.

That is a deliberate limit. Each listed model has been run end to end, its download size and memory requirement are measured rather than guessed, and its licence has been read. A model that has not gone through those checks is not listed.

## Which is better?

We do not have a comparison we could stand behind. Measuring the two runtimes fairly on the same iPhone, with the same model and the same settings, is real work, and we have not done it. Figures published by others use different protocols that cannot be put side by side.

What can be said without a benchmark:

- If you use OnDeviceAI, the question is settled for you: the models are MLX.
- If you want to load any GGUF file you find, you need an app built on llama.cpp.
- The format does not change what a model knows. The same model, at the same quantization, is the same model.

?? Can I use a GGUF file I already have in OnDeviceAI?
No. The app only runs the models in its catalogue, which are MLX conversions.

?? Is an MLX model the original model?
It is a conversion of the publisher's model, usually made by someone else. The licence is still the publisher's. See [model licences](page:guides/model-licenses).

?? Does Apple Intelligence use MLX or GGUF?
Neither concerns you there. Apple's model is part of the system, and apps reach it through a system framework. See [Apple Intelligence in the app](page:features/apple-intelligence).
