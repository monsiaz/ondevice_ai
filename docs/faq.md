# Questions and answers

Answers describe version 2.0, the version on the App Store, unless they say otherwise.

## Which devices can run the app?

An iPhone or iPad running iOS 26 or iPadOS 26.

Apple Intelligence needs a device that supports it, with Apple Intelligence turned on in the Settings app. If your device does not support it, the app says so and you can use a downloaded model.

A downloaded model needs free storage for its files and enough memory to run. [`data/catalog.json`](../data/catalog.json) lists the iPhone and iPad models the app knows, with their chip, their memory and whether they support Apple Intelligence.

## Why does the app say a model does not fit my device?

Each model has a memory requirement. The app compares it with the memory of your device and flags a model that needs more.

In the published catalog the requirement is 1.75 times the peak memory measured while the model was running on a Mac, rounded up. It is a rule with headroom, not a measurement on a phone. [`data/README.md`](../data/README.md) gives the details.

The app also shows the size of a download before it starts.

## Where are my conversations and the models stored?

On your device. Conversations and settings are stored by the app, and downloaded models are kept in the app's own storage. The app has no account and no server.

## How do I delete my data?

- One conversation: open History, swipe the conversation to the left and tap Delete.
- All conversations: open Settings in the app and tap Delete all conversations.
- A model: on the Models screen, tap the trash icon next to a downloaded model.
- Everything: delete the app. That removes conversations, settings and models.

The same steps are on https://monsiaz.github.io/ondevice_ai/en/your-choices/.

## How do I report a wrong or inappropriate answer?

Press and hold the answer and choose Report. The app prepares an email to the developer, and nothing is sent unless you send that email. You can also write to simon.azoulay.pro@gmail.com or open an issue in this repository with the bug report template. Do not paste anything private into a public issue.

## Does the app work without a connection?

Yes, once a model is on your device. The network is used only to download a model you asked for.

## Is the source code available?

Part of it. This repository holds the website, the model data, the documentation and a Swift package with the contract between the app and its engines, the catalog code, the download state machine and the conversation store. The engines, the interface and the rest of the application are closed source.
