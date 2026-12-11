# OnDeviceAICore

The parts of OnDeviceAI that are published as source: a Swift package with no dependency, built and tested on its own. The engines, the interface and the rest of the application are not in this repository.

| Module | What it holds |
|---|---|
| `Inference` | The contract both engines implement: the choice of engine, the turns of a conversation, the stream of generation events, the failure type and the reply style. |
| `ModelCatalog` | Decoding and validation of `data/catalog.json`, eligibility of a model by device memory, devices and chips, and the speed figure of a model on a device. One test decodes the catalog published in this repository. |
| `ModelStore` | The state of each model on the device (not downloaded, downloading, paused, downloaded, failed, not enough space) and the library that drives it through a downloader protocol. The tests use a fake downloader; the real one is not published. |
| `Conversations` | Conversations and saved prompts stored with SwiftData, the two stores (save, delete, search, reorder) and the rule that derives a title from the first user message. |

## Build and test

Requires Swift 6.2 or later and macOS 26.

```sh
swift build --package-path Packages/OnDeviceAICore
swift test --package-path Packages/OnDeviceAICore
```
