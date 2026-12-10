# OnDeviceAI

OnDeviceAI is a chat assistant for iPhone that runs language models on the device. It uses Apple Intelligence on iPhones that support it, or open models downloaded from Hugging Face and run locally with MLX.

- Every reply is generated on the device.
- Conversations are stored on the device. The app has no account, no analytics and no tracking.
- The app uses the network only to download a model from Hugging Face when you ask for it.
- History with search, custom instructions, light and dark appearance.
- Interface in English, French, Spanish and German.
- Requires iOS 26 or later.

## This repository

This repository hosts the app's website only. It does not contain the source code of the app.

| File | Page |
|---|---|
| `index.html` | Home page: https://monsiaz.github.io/ondevice_ai/ |
| `privacy.html` | Privacy policy |
| `support.html` | Support and common questions |
| `choices.html` | How to delete what the app stores |
| `LICENSES.md` | Open source software used by the app |

The site is plain HTML, CSS and JavaScript, with no build step. `style.css` holds the shared styles and `home.css` the home page. `script.js` draws the line that runs through each page, using `line-path.js` to build its path and the GSAP files in `vendor/gsap/` to animate it. `assets/` holds the logo, the icons and the social image. Run the tests of the path builder with `node --test line-path.test.mjs`.

## Contact

Simon Azoulay, [@SimonAzoulayFr](https://x.com/SimonAzoulayFr) on X.

© 2026 Simon Azoulay. All rights reserved.
