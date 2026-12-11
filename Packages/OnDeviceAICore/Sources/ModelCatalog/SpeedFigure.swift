import Foundation

/// A generation speed someone measured on a named device and published.
public struct PublishedSpeed: Sendable, Equatable, Decodable {
    /// The name of a `SupportedDevice`.
    public let device: String
    public let tokensPerSecond: Double
    public let source: String
    public let url: URL
}

/// A place the speed figures of the catalog come from.
public struct SpeedSource: Sendable, Equatable, Decodable, Identifiable {
    public let name: String
    public let url: URL

    public var id: String { name }
}

/// What the catalog knows about the speed of a model on a device.
public enum SpeedFigure: Sendable, Equatable {
    case measured(PublishedSpeed)
    case estimated(tokensPerSecond: Double)
    case unknown
}

public extension Catalog {
    /// A measurement published for this very device comes before the estimate of its chip.
    func speed(of model: CatalogModel, on device: SupportedDevice) -> SpeedFigure {
        if let published = model.publishedSpeeds.first(where: { $0.device == device.name }) {
            return .measured(published)
        }
        if let tokensPerSecond = chip(of: device)?.speed?.tokensPerSecond(for: model) {
            return .estimated(tokensPerSecond: tokensPerSecond)
        }
        return .unknown
    }
}
