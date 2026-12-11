import Foundation

public struct Catalog: Sendable, Equatable, Decodable {
    public let benchmark: BenchmarkProvenance
    public let chips: [DeviceChip]
    public let devices: [SupportedDevice]
    public let models: [CatalogModel]
    public let speedSources: [SpeedSource]

    public func chip(of device: SupportedDevice) -> DeviceChip? {
        chips.first { $0.name == device.chip }
    }

    public func device(identifiedBy identifier: String) -> SupportedDevice? {
        devices.first { $0.identifiers.contains(identifier) }
    }
}

/// Where and when every `ModelBenchmark` of the catalog was measured.
public struct BenchmarkProvenance: Sendable, Equatable, Decodable {
    public let day: String
    public let machine: String
    public let chip: String
    public let runtime: String

    public var date: Date? { try? Date(day, strategy: .iso8601.year().month().day()) }
}
