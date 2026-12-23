// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "Examples",
    platforms: [.iOS(.v17), .macOS(.v14)],
    targets: [
        .target(name: "Examples"),
        .testTarget(name: "ExamplesTests", dependencies: ["Examples"]),
    ]
)
