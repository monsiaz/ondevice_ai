slug: offline
title: Offline AI chat on iPhone, no connection needed | OnDeviceAI
h1: Works on a plane, in the subway, anywhere
description: OnDeviceAI answers without a connection once a model is on your iPhone. The network is used for one thing only: downloading a model you asked for.
updated: 2026-12-11
related: features/privacy-by-design, features/model-library, guides/ai-without-internet, guides/run-llm-on-iphone
---
Most chat assistants send each question to a data centre and wait for the answer to come back. OnDeviceAI does the work on the iPhone itself. Once a model is on the device, the app answers with no Wi-Fi and no cellular signal.

## What works without a connection

Everything you do in a conversation:

- asking a question and reading the answer as it is written
- stopping an answer part way and copying any message
- reopening an earlier conversation from History and searching through it
- changing your custom instructions or the appearance of the app

Airplane mode changes nothing to any of this. The model, your conversations and your settings are all stored on the device.

## The one time the app goes online

The app uses the network to download a model from Hugging Face, and only after you tap Download. The size of the file is shown before you start, from {{smallest_live_download}} to {{largest_live_download}} for the {{models_live}} models of version {{live_version}}. When the download is finished, you can switch the connection off for good.

On a device that supports Apple Intelligence, with Apple Intelligence turned on, there is nothing to download in the app: it uses the model Apple built into the system.

## Before you leave

1. At home, on Wi-Fi, open the model menu on the chat screen and choose Manage models.
2. Download the model you want and tap Use.
3. Send one message to check that it answers.

That is all the preparation a flight or a weekend without coverage needs.

## What it does not do

A model that runs offline knows what it learned when it was trained and nothing after. It cannot look up today's news, a price or a timetable, and the app has no web search. Language models can also be wrong: check anything important.

You also need the connection once. An iPhone without Apple Intelligence and without a downloaded model cannot answer, so do the download before you need it. The [guide to AI without internet](page:guides/ai-without-internet) goes through the details.
