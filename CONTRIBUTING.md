# Contributing

This repository holds the public model data of OnDeviceAI, a small Swift package and code examples. The two apps are closed source, so some kinds of contribution are possible and others are not.

## Welcome

- **A bug in the app.** Open an issue with the bug report template. Give the version of the app, the device, the system version, the model in use, and the steps that lead to the problem.
- **A wrong or inappropriate answer.** Report it from the app: nothing is sent unless you send it. You can also open a bug report here. Name the model and quote the question and the answer, but do not paste anything private: issues are public.
- **A model you would like to see.** Open an issue with the model request template and link the model's page on Hugging Face. A model is listed only when its licence allows it and when it passes the checks described in [data/README.md](data/README.md).
- **A wrong figure or a broken link** in `data/` or the README. An issue is enough, and a pull request is welcome. Give the source of the corrected figure.
- **A fix to the published package, the examples or the scripts** in `Packages/OnDeviceAICore`, `examples/` and `scripts/`. Open an issue first for anything larger than a small fix.

A mistake on [ondevice.azcode.tech](https://ondevice.azcode.tech/en/) is welcome as an issue too, although the site is built from another repository.

## Not possible

- Code contributions to the apps themselves. Their source is not in this repository.
- Requests for the source code of the engines or the interface.

## Before opening a pull request

```sh
python3 scripts/validate-catalog.py
swift test --package-path Packages/OnDeviceAICore
swift test --package-path examples/swift
(cd examples/kotlin && ./gradlew test)
```

Keep a pull request to one intention, say what changed and why, and list the checks you ran with their result.

## Contact

s.azoulay@azcode.tech
