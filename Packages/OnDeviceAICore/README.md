# OnDeviceAICore

The parts of OnDeviceAI that are published as source: a Swift package with no dependency, built and tested on its own. The engines, the interface and the rest of the application are not in this repository.

| Module | What it holds |
|---|---|
| `Inference` | The contract both engines implement: the choice of engine, the turns of a conversation, the stream of generation events, the failure type and the reply style. |

## Build and test

Requires Swift 6.2 or later and macOS 26.

```sh
swift build --package-path Packages/OnDeviceAICore
swift test --package-path Packages/OnDeviceAICore
```
