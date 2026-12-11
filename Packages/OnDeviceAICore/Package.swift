// swift-tools-version: 6.2
import PackageDescription

let package = Package(
    name: "OnDeviceAICore",
    platforms: [.iOS(.v26), .macOS(.v26)],
    products: [
        .library(name: "Inference", targets: ["Inference"]),
        .library(name: "ModelCatalog", targets: ["ModelCatalog"]),
        .library(name: "ModelStore", targets: ["ModelStore"]),
        .library(name: "Conversations", targets: ["Conversations"]),
    ],
    targets: [
        .target(name: "Inference"),
        .target(name: "ModelCatalog"),
        .target(name: "ModelStore"),
        .target(name: "Conversations", dependencies: ["Inference"]),
        .testTarget(name: "InferenceTests", dependencies: ["Inference"]),
        .testTarget(name: "ModelCatalogTests", dependencies: ["ModelCatalog"]),
        .testTarget(name: "ModelStoreTests", dependencies: ["ModelStore"]),
        .testTarget(name: "ConversationsTests", dependencies: ["Conversations"]),
    ],
    swiftLanguageModes: [.v6]
)
