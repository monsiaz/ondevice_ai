slug: private-ai-no-account
title: Private AI with no account: what stays on iPhone | OnDeviceAI
h1: An assistant that does not know who you are
description: OnDeviceAI has no account, no server and no analytics. What stays on your iPhone, the one network request the app makes, and how to check it.
updated: 2026-12-11
related: features/privacy-by-design, privacy, your-choices, guides/what-is-on-device-ai
---
Most assistants start with a sign-up form. An email address, sometimes a phone number, and from then on every question is attached to a name.

OnDeviceAI has no sign-up, because it has nothing to sign you up to. The app has no server. This page says exactly what that means, including the one case where the app uses the network.

## No account

You install the app and write. No email, no phone number, no sign in with Apple. The developer has no list of users and no way to build one.

Your conversations are kept on the iPhone where you had them.

## What stays on your iPhone

- **Your conversations.** Questions and answers are stored on the device so you can reopen and search them. You can delete one, or all of them.
- **Your settings.** The selected model, the appearance, your custom instructions.
- **The models you download.** They sit in the app's own storage, and you can delete them.

Answers are computed on the phone's chip, either by Apple Intelligence, the model built into the system on supported devices, or by an open model run with MLX. Your text is not sent anywhere to be processed.

## The one time the app uses the network

To download a model, when you ask for it. The files come from Hugging Face, the site where publishers host their models.

That request tells Hugging Face which model files you want. Like any internet connection, it carries technical information such as your IP address. It contains nothing from your conversations. Hugging Face is the only third party the app contacts.

## What the app does not contain

No analytics, no advertising, no tracking. The app does not tell the developer which features you use or how often you open it.

There is one way to send something to the developer, and it is in your hands: press and hold an answer and choose to report it. That opens an email, which leaves only if you send it.

## What is outside the app's control

Being precise matters more than sounding absolute.

- **Device backups.** If you back up your iPhone with iCloud or a computer, the app's conversations are part of that backup, under Apple's terms.
- **Apple Intelligence.** When you choose it, the reply comes from Apple's model on your device, and Apple's own terms and privacy information apply to it.
- **What you share.** Copying an answer into another app hands it to that app.
- **This website.** It is a set of static pages with no cookies and no analytics script. Its host, like any host, receives the technical information of your connection.

## How to check for yourself

You do not have to take this page's word for it.

1. Download a model, then turn on Airplane Mode. The app keeps answering.
2. Read the app's privacy label on the App Store, which Apple requires every developer to fill in.
3. Read the [privacy policy](page:privacy). It is short.

To remove what the app stored, [Your choices](page:your-choices) lists each step. Deleting the app removes everything.

?? Is it really free, with no account? Where is the catch?
Running the model costs the developer nothing, since your phone does the work. There are no servers to pay for, so there is nothing to sell you.

?? Can the developer read my conversations?
No. They are never sent to him. He sees an answer only if you choose to report it by email.

?? Is a private assistant also a correct one?
No. Privacy is about who sees your text. A model on the device can still be wrong, so check anything important.
