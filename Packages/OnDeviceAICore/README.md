# OnDeviceAICore

The parts of OnDeviceAI that are published as source: a Swift package with no dependency, built and tested on its own. The engines, the interface and the rest of the application are not in this repository.

| Module | What it holds |
|---|---|
| `Inference` | The contract both engines implement: the choice of engine, the turns of a conversation, the stream of generation events, the failure type and the reply style. |
| `ModelCatalog` | Decoding and validation of `data/catalog.json`, eligibility of a model by device memory, devices and chips, and the speed figure of a model on a device. One test decodes the catalog published in this repository. |

## Build and test

Requires Swift 6.2 or later and macOS 26.

```sh
swift build --package-path Packages/OnDeviceAICore
swift test --package-path Packages/OnDeviceAICore
```
