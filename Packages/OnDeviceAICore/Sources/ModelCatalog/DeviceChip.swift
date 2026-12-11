public struct DeviceChip: Identifiable, Sendable, Equatable, Decodable {
    public let name: String
    /// Absent when no published measurement supports an estimate for this chip.
    public let speed: SpeedEstimate?

    public var id: String { name }
}

/// Predicts the time a chip takes per token from the weights a model reads for each token:
/// `interceptMilliseconds + millisecondsPerGigabyte * languageWeightBytes / 1e9`. `data/README.md` explains the fit.
public struct SpeedEstimate: Sendable, Equatable, Decodable {
    public enum Basis: String, Sendable, Decodable {
        /// Fitted on published measurements of this chip.
        case measured
        /// Scaled from a measured chip with the ratio published measurements give between the two chips.
        case extrapolated
    }

    public let millisecondsPerGigabyte: Double
    public let interceptMilliseconds: Double
    public let basis: Basis
    public let smallestWeightBytes: Int64
    public let largestWeightBytes: Int64

    /// nil for a model lighter or heavier than those the line was fitted on.
    public func tokensPerSecond(for model: CatalogModel) -> Double? {
        guard (smallestWeightBytes ... largestWeightBytes).contains(model.languageWeightBytes) else { return nil }
        return 1000 /
            (interceptMilliseconds + millisecondsPerGigabyte * Double(model.languageWeightBytes) / 1_000_000_000)
    }
}
