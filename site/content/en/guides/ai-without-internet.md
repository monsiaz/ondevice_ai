slug: ai-without-internet
title: AI without internet: what works offline on iPhone | OnDeviceAI
h1: Using an AI assistant with no connection
description: An AI assistant can work with no internet if the model is on the phone. What that takes on an iPhone, what works offline and what does not.
updated: 2026-12-11
related: features/offline, guides/what-is-on-device-ai, guides/run-llm-on-iphone, guides/private-ai-no-account
---
Most assistants stop when the connection does. Your question travels to a data centre, a model there writes the answer, and the answer travels back. No network, no answer.

An assistant works offline when the model is on the device. That is the only condition, and it has consequences worth knowing before you board a plane.

## What has to happen while you are still online

One thing: the model must already be on the iPhone.

- With **Apple Intelligence**, the model is part of the system on [supported devices](page:guides/apple-intelligence-supported-devices). It has to be turned on in the Settings app, and the system must have finished fetching it.
- With an **open model**, you download it once in OnDeviceAI. The files are large, from {{smallest_live_download}} to {{largest_live_download}} among the models the app offers today, so do it on Wi-Fi before you leave.

That download is the only time the app uses the network.

## What works offline

Once a model is on the device, everything the app does:

- asking questions and getting answers, streamed as they are written;
- reopening and searching your earlier conversations;
- switching between models you have already downloaded;
- changing your custom instructions or the appearance.

You can test it at home. Turn on Airplane Mode, open the app, ask something.

## What does not work offline

- **Downloading a new model.** If you want a second model for the trip, get it before.
- **Anything recent.** A model knows what was in its training text and nothing after. It does not look things up. Offline or online, OnDeviceAI does not search the web.
- **Checking the answer.** Models can be wrong, and without a connection you cannot verify. Keep that in mind for anything that matters.

## Where it is useful

On a plane, in the subway, abroad without a data plan, in a building with no signal. Also in the ordinary case where the connection is poor: an assistant on the device answers at the same speed in a tunnel and on fibre.

Typical offline uses are the ones that need no fresh information: rephrasing a message, summarising notes you paste in, explaining a concept, drafting an outline, translating a paragraph, working through a piece of code.

## Battery and heat

Running a model is real work for the phone's processor. Long sessions use battery and warm the device, more so with larger models. We have not measured consumption, so we give no figure. A lighter model such as [Llama 3.2 1B](page:models/llama-3-2-1b) is the reasonable choice when you are far from a charger.

?? Do I need Wi-Fi to use OnDeviceAI?
Only to download a model. After that, no connection is needed. See [how the app works offline](page:features/offline).

?? Does the app send anything when the connection comes back?
No. There is no server to send to, and no analytics. Conversations stay on the device. The [privacy policy](page:privacy) gives the detail.

?? Which model should I download before a trip?
One that fits your memory comfortably. The guide to [choosing a model](page:guides/best-llm-for-iphone) explains how to tell.
