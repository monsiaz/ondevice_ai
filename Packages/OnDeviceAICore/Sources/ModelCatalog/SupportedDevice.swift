public struct SupportedDevice: Identifiable, Sendable, Equatable, Decodable {
    public enum Kind: String, Sendable, Decodable {
        case iphone, ipad
    }

    public let name: String
    public let kind: Kind
    public let year: Int
    public let chip: String
    public let memoryGB: Int
    public let appleIntelligence: Bool
    /// Hardware identifiers such as "iPhone18,1"; empty when none could be confirmed.
    public let identifiers: [String]

    public var id: String { name }

    /// Devices report a little less than their nominal memory, so the nominal figure is read in decimal gigabytes.
    public func canRun(_ model: CatalogModel) -> Bool {
        Int64(memoryGB) * 1_000_000_000 >= model.minimumMemoryBytes
    }
}
