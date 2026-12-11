// swift-tools-version: 6.2
import PackageDescription

let package = Package(
    name: "OnDeviceAICore",
    platforms: [.iOS(.v26), .macOS(.v26)],
    products: [
        .library(name: "Inference", targets: ["Inference"]),
        .library(name: "ModelCatalog", targets: ["ModelCatalog"]),
    ],
    targets: [
        .target(name: "Inference"),
        .target(name: "ModelCatalog"),
        .testTarget(name: "InferenceTests", dependencies: ["Inference"]),
        .testTarget(name: "ModelCatalogTests", dependencies: ["ModelCatalog"]),
    ],
    swiftLanguageModes: [.v6]
)
