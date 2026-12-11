import Foundation

public func decodeCatalog(_ json: Data) throws(CatalogDecodingFailure) -> Catalog {
    let catalog: Catalog
    do {
        catalog = try JSONDecoder().decode(Catalog.self, from: json)
    } catch {
        throw .malformedJSON(description: String(describing: error))
    }
    guard catalog.benchmark.date != nil else { throw .invalidBenchmarkDay(catalog.benchmark.day) }
    try validate(catalog.models)
    try validate(catalog.devices, chips: catalog.chips)
    return catalog
}

private func validate(_ models: [CatalogModel]) throws(CatalogDecodingFailure) {
    guard !models.isEmpty else { throw .emptyCatalog }
    var seenIDs = Set<String>()
    for model in models {
        guard hasRepositoryShape(model.id) else { throw .invalidID(model.id) }
        guard seenIDs.insert(model.id).inserted else { throw .duplicateID(model.id) }
        guard model.downloadBytes > 0, model.minimumMemoryBytes > 0,
              (1 ... model.downloadBytes).contains(model.languageWeightBytes)
        else {
            throw .nonPositiveSize(modelID: model.id)
        }
        guard model.contextTokens > 0 else { throw .invalidContext(modelID: model.id) }
        guard !model.strengths.isEmpty else { throw .noStrength(modelID: model.id) }
        guard model.license.url.scheme == "https" else { throw .insecureLicenseURL(modelID: model.id) }
        guard isPlausible(model.benchmark) else { throw .invalidBenchmark(modelID: model.id) }
        guard arePlausible(model.publishedSpeeds) else { throw .invalidPublishedSpeed(modelID: model.id) }
    }
}

private func isPlausible(_ benchmark: ModelBenchmark) -> Bool {
    benchmark.qualityTotal > 0
        && (0 ... benchmark.qualityTotal).contains(benchmark.qualityPassed)
        && benchmark.tokensPerSecond > 0
        && benchmark.peakMemoryBytes > 0
}

private func isPlausible(_ speed: SpeedEstimate) -> Bool {
    speed.millisecondsPerGigabyte > 0 && speed.interceptMilliseconds >= 0
        && speed.smallestWeightBytes > 0 && speed.smallestWeightBytes <= speed.largestWeightBytes
}

private func arePlausible(_ speeds: [PublishedSpeed]) -> Bool {
    Set(speeds.map(\.device)).count == speeds.count
        && speeds.allSatisfy { $0.tokensPerSecond > 0 && $0.url.scheme == "https" && !$0.source.isEmpty }
}

private func validate(_ devices: [SupportedDevice], chips: [DeviceChip]) throws(CatalogDecodingFailure) {
    guard !devices.isEmpty else { throw .noDevice }
    for chip in chips {
        guard chip.speed.map(isPlausible) ?? true else { throw .invalidChip(chip.name) }
    }
    let chipNames = Set(chips.map(\.name))
    guard chipNames.count == chips.count else { throw .duplicateChip }
    var seenNames = Set<String>()
    var seenIdentifiers = Set<String>()
    for device in devices {
        guard seenNames.insert(device.name).inserted else { throw .duplicateDevice(device.name) }
        guard !device.name.isEmpty, device.memoryGB > 0, chipNames.contains(device.chip) else {
            throw .invalidDevice(device.name)
        }
        for identifier in device.identifiers {
            guard seenIdentifiers.insert(identifier).inserted else { throw .duplicateDevice(identifier) }
        }
    }
}

private func hasRepositoryShape(_ id: String) -> Bool {
    let parts = id.split(separator: "/", omittingEmptySubsequences: false)
    guard parts.count == 2 else { return false }
    return parts.allSatisfy { part in
        !part.isEmpty && !part.contains("..") && part != "." && part.utf8.allSatisfy(isRepositoryNameByte)
    }
}

private func isRepositoryNameByte(_ byte: UInt8) -> Bool {
    switch byte {
    case UInt8(ascii: "a") ... UInt8(ascii: "z"),
         UInt8(ascii: "A") ... UInt8(ascii: "Z"),
         UInt8(ascii: "0") ... UInt8(ascii: "9"),
         UInt8(ascii: "-"), UInt8(ascii: "_"), UInt8(ascii: "."):
        true
    default:
        false
    }
}
