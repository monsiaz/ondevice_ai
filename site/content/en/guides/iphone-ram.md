slug: iphone-ram
title: How much RAM does each iPhone have? | OnDeviceAI
h1: iPhone memory, model by model, and what it lets you run
description: The memory of every iPhone that runs iOS 26, with the source of each figure, since Apple publishes none, and what it means for local AI models.
updated: 2026-12-11
related: devices/iphone, guides/best-llm-for-iphone, guides/apple-intelligence-supported-devices, devices/ipad
---
Apple does not say how much memory an iPhone has. The figure is absent from the product pages and from the technical specifications. Yet memory is what decides which language models a phone can run.

Here is the memory of each iPhone that runs iOS 26, and where each figure comes from.

## The table

{{table:iphone_memory}}

## Where these figures come from

Since Apple publishes nothing, every figure here is second-hand, and it is fair to say how.

- **Most models**: the infobox of each iPhone's Wikipedia article and Wikipedia's [list of iPhone models](https://en.wikipedia.org/wiki/List_of_iPhone_models).
- **Recent models**: confirmations found in Xcode, Apple's developer tool, and reported by MacRumors for the [iPhone 17 Pro and iPhone Air](https://www.macrumors.com/2025/09/09/iphone-17-pro-iphone-air-ram-amounts/), the [iPhone 17e](https://www.macrumors.com/2026/03/05/iphone-17e-has-8gb-of-ram/) and the [iPhone 18 Pro](https://www.macrumors.com/2026/09/10/iphone-18-pro-max-battery-capacities-ram/).
- **iPhone Duo**: the figure comes from [iFixit's device page](https://www.ifixit.com/Device/iPhone_Duo) and everymac.com. It does not come from a teardown of the memory chip, so treat it as the least certain line of the table.

The figures were read on {{benchmark_day}}.

## Why memory matters for a language model

A model is loaded into memory in full before it writes its first word, and it stays there while you chat. The system and your other apps need their share too. If the model does not fit, it does not run.

Storage is a different matter. Storage is where the downloaded file sits. A phone with plenty of free storage and little memory can keep a big model and still not be able to run it.

## From memory to models

Each model in our catalogue has a minimum memory. For example, [Llama 3.2 1B](page:models/llama-3-2-1b) asks for {{memory:llama-3-2-1b}}, [Qwen3 1.7B](page:models/qwen3-1-7b) for {{memory:qwen3-1-7b}}, [Llama 3.2 3B](page:models/llama-3-2-3b) for {{memory:llama-3-2-3b}}, [Qwen3 4B](page:models/qwen3-4b) for {{memory:qwen3-4b}} and [Gemma 3n E2B](page:models/gemma-3n-e2b) for {{memory:gemma-3n-e2b}}.

That minimum is a rule, not a measurement on a phone: we measure the model's peak memory on a Mac and multiply it by 1.75, to leave room for the system and for long conversations.

The device pages apply the rule for you and list what fits:

- [iPhone 18 Pro and Pro Max](page:devices/iphone-18-pro)
- [iPhone 17 Pro and Pro Max](page:devices/iphone-17-pro)
- [iPhone 17](page:devices/iphone-17)
- [iPhone 16 Pro and Pro Max](page:devices/iphone-16-pro)
- [iPhone 16 and 16 Plus](page:devices/iphone-16)
- [iPhone 15 Pro and Pro Max](page:devices/iphone-15-pro)
- [iPhone 15 and iPhone 14](page:devices/iphone-15-and-14)

In the app, the Models screen does the same check on your own device and flags the models that need more memory than it has.

## Memory and Apple Intelligence

Apple gives no memory requirement for Apple Intelligence. Set side by side, the table above and the [list of supported devices](page:guides/apple-intelligence-supported-devices) show that the supported iPhones are those with more memory. That is an observation, not a statement from Apple.

?? How do I see the memory of my own iPhone?
iOS does not show it in the Settings app. Find your model name under Settings, General, About, then look it up in the table above.

?? Is memory the same as storage?
No. Storage, the figure Apple sells, holds your files and the downloaded model. Memory is the working space a model needs while it runs.

?? What about iPad?
iPad memory varies more, from one generation and one storage size to the next. See [what your iPad can run](page:devices/ipad).
