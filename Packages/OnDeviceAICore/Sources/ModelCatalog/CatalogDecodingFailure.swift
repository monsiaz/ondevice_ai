public enum CatalogDecodingFailure: Error, Sendable, Equatable {
    case malformedJSON(description: String)
    case emptyCatalog
    case duplicateID(String)
    case invalidID(String)
    case nonPositiveSize(modelID: String)
    case invalidContext(modelID: String)
    case invalidBenchmark(modelID: String)
    case invalidPublishedSpeed(modelID: String)
    case noStrength(modelID: String)
    case insecureLicenseURL(modelID: String)
    case invalidBenchmarkDay(String)
    case noDevice
    case duplicateDevice(String)
    case invalidDevice(String)
    case invalidChip(String)
    case duplicateChip
}
