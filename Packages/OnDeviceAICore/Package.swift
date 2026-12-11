// swift-tools-version: 6.2
import PackageDescription

let package = Package(
    name: "OnDeviceAICore",
    platforms: [.iOS(.v26), .macOS(.v26)],
    products: [
        .library(name: "Inference", targets: ["Inference"]),
    ],
    targets: [
        .target(name: "Inference"),
        .testTarget(name: "InferenceTests", dependencies: ["Inference"]),
    ],
    swiftLanguageModes: [.v6]
)
