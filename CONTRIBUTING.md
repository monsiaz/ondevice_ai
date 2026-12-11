# Contributing

Thank you for taking the time. This repository holds the website of OnDeviceAI, its public model data, its documentation and a small Swift package. The rest of the application is closed source, so some kinds of contribution are possible and others are not.

## Welcome

- **A bug in the app.** Open an issue with the bug report template. Give the version of the app, the device, the iOS or iPadOS version, the model in use, and the steps that lead to the problem.
- **A wrong or inappropriate answer.** In the app, press and hold the answer and choose Report: the app prepares an email and nothing is sent unless you send it. You can also open a bug report here. Name the model and quote the question and the answer, but do not paste anything private: issues are public.
- **A model you would like to see.** Open an issue with the model request template and link the model's page on Hugging Face. A model is listed only when its licence allows it and when it passes the checks described in [data/README.md](data/README.md).
- **A wrong figure or a broken link** in `data/`, `docs/` or the website. An issue is enough, and a pull request is welcome. Give the source of the corrected figure.
- **A fix to the published package or scripts** in `Packages/OnDeviceAICore` and `scripts/`. Open an issue first for anything larger than a small fix.

## Not possible

- Code contributions to the application itself. Its source is not in this repository.
- Requests for the source code of the engines or the interface.

## Before opening a pull request

```sh
python3 scripts/validate-catalog.py
swift test --package-path Packages/OnDeviceAICore
python3 site/build.py && python3 -m unittest discover -s site/tests
```

The website is built from `site/`: edit the content or the generator, never the built pages. Keep a pull request to one intention, say what changed and why, and list the checks you ran with their result.

## Contact

simon.azoulay.pro@gmail.com, or [@SimonAzoulayFr](https://x.com/SimonAzoulayFr) on X.
