# How OnDeviceAI works

OnDeviceAI is a chat assistant for iPhone and iPad. Every answer is generated on the device. This page describes version 2.0, the version on the App Store, and marks what belongs to the upcoming version 2.1.

## Two engines

The app can produce an answer in two ways. Both run on the device, and you choose between them from the model menu on the chat screen.

1. Apple Intelligence. On a device that supports Apple Intelligence, with Apple Intelligence turned on, the app uses the model Apple built into the system. There is nothing to download in the app.
2. Open models. On any device running iOS 26 or iPadOS 26, you can download an open-weight language model, such as Llama, Qwen, SmolLM or Gemma, and the app runs it locally with MLX, Apple's machine learning library for Apple silicon.

The app shows the download size of each model before you download it and tells you when a model needs more memory than your device has.

## What is downloaded, and from where

The app itself contains no model. When you tap Download on a model, the app fetches three kinds of files from the model's repository on huggingface.co:

- the weights of the model (`.safetensors`),
- its configuration (`.json`),
- its chat template (`.jinja`), a text template read by the tokenizer.

These files are data read by the MLX library that ships in the app. No executable code is downloaded, and a download does not add or change a feature of the app.

The list of models, with the exact size of each download and the memory it needs, is in [`data/catalog.json`](../data/catalog.json). [`data/README.md`](../data/README.md) says how each figure was obtained.

## What is stored on the device

- Your conversations, so you can reopen and search them.
- Your settings: the selected model, the appearance and your custom instructions.
- The models you downloaded, in the app's own storage.

You can delete a conversation, all conversations or a model in the app. Deleting the app removes everything it stored.

## What the network is used for

Only to download a model from Hugging Face, after you ask for it. The request tells Hugging Face which files you want and carries the usual technical information of any internet connection, such as your IP address. No conversation content is sent.

The app has no account, no server of its own, no analytics and no advertising. Once a model is on the device, chatting needs no connection.

## Upcoming in version 2.1

Version 2.1 is not released. It is planned to add:

- Attachments. A text file, a PDF or a photo can be attached to a message. Its text is read on the device and kept with the message; the file or photo itself is not copied into the app.
- Downloads that continue while the app is in the background and resume after an interruption. Every downloaded file is checked against the size and hash published by Hugging Face.
- A model library that lists what the device can run and says why a model does not fit.
- Actions for Shortcuts and Siri (ask a question, summarize, rewrite, translate, start a new chat). With Apple Intelligence they answer without opening the app. With a downloaded model the app comes to the foreground, because the model needs the GPU.
- An optional app lock that uses Face ID, Touch ID or the passcode through iOS, and ephemeral chats that are never saved.

## What is open in this repository

The contract between the app and its engines, the catalog code and the download state machine are published as a Swift package in [`Packages/OnDeviceAICore`](../Packages/OnDeviceAICore). The engines, the interface and the rest of the application are closed source. See [engineering notes](engineering-notes.md).
