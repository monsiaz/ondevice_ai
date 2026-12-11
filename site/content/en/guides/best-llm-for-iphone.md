slug: best-llm-for-iphone
title: Best local LLM for your iPhone: how to choose | OnDeviceAI
h1: Which model should you download?
description: There is no single best model for an iPhone. Choose with four criteria from our catalogue: memory, download size, quality score and licence.
updated: 2026-12-11
related: models, guides/iphone-ram, guides/model-licenses, features/model-library
---
"Best" depends on the phone in your hand. A model that answers well and does not fit in memory is of no use to you. This guide gives the criteria we use in the [model catalogue](page:models), in the order that matters, and says where each figure comes from.

## 1. Memory decides first

A model must fit in your device's memory while it runs. Each model page gives a minimum memory. Compare it with [the memory of your iPhone](page:guides/iphone-ram).

That minimum is a rule, not a measurement on a phone. We measure the peak memory of each model on a Mac, multiply it by 1.75 to leave room for the system and for long chats, and round up. It errs on the careful side.

In the app, you do not have to do this comparison. The Models screen tells you when a model needs more memory than your device has, and points out the one it recommends.

## 2. Then size and patience

A larger model generally answers better and writes more slowly. It also takes longer to download and more storage. Among the models the app offers today, downloads go from {{smallest_live_download}} to {{largest_live_download}}.

On speed, we have to be honest about what is known. Estimates for phones exist only for three chips: the A20 Pro and the A19 Pro, from published runs on named devices, and the A18 Pro, extrapolated and checked against a single published figure. For every other chip there is no measurement we could stand behind, so the [device pages](page:devices/iphone) show none.

## 3. Quality, measured roughly

Each model in the catalogue has a quality score: {{score:llama-3-2-3b}} for [Llama 3.2 3B](page:models/llama-3-2-3b), {{score:llama-3-2-1b}} for [Llama 3.2 1B](page:models/llama-3-2-1b), for example.

The score is the number of right answers to 30 questions: 10 facts, 10 reasoning problems, 10 questions in French. It was measured on {{benchmark_day}} and moves by a point or two between runs. It ranks models roughly. It is not a benchmark of record, and it says nothing about your own subjects. The score is published on this site; version {{live_version}} of the app does not show it.

## 4. Licence, if you use the answers for work

Some models are under Apache 2.0, which is permissive. Others come with conditions. If you plan a commercial use, read the guide to [model licences](page:guides/model-licenses) before you choose.

## The models available today

{{table:live_models}}

## A way to decide

- **Your device supports Apple Intelligence**: try it first, there is nothing to download. Add an open model if you want to compare.
- **Memory is tight**: take [Llama 3.2 1B](page:models/llama-3-2-1b) ({{size:llama-3-2-1b}}, needs {{memory:llama-3-2-1b}}) or [Qwen3 1.7B](page:models/qwen3-1-7b) ({{size:qwen3-1-7b}}, needs {{memory:qwen3-1-7b}}).
- **You have room**: [SmolLM3 3B](page:models/smollm3-3b) and [Llama 3.2 3B](page:models/llama-3-2-3b) score higher in our check, {{score:smollm3-3b}} and {{score:llama-3-2-3b}}, and ask for {{memory:smollm3-3b}} of memory.
- **Unsure**: download two and ask both the same question you would really ask. A model you do not keep is easy to delete.

?? Is a bigger model always better?
Not always. In our check some small models match larger ones, and a big model on a phone short on memory is slow or does not load. Fit comes first.

?? Which model is best for languages other than English?
Check the languages the publisher declares on each [model page](page:models). Several publishers declare none. In that case the page says so and we do not guess.

?? Why do other sites recommend other models?
They may use another app, another model format or other criteria. This page only ranks the models OnDeviceAI offers, with the figures in its catalogue.
