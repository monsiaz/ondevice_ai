import Foundation

public struct CatalogModel: Identifiable, Sendable, Equatable, Decodable {
    public let id: String
    public let name: String
    public let publisher: String
    public let family: String
    public let parameterCount: String
    public let quantization: String
    public let downloadBytes: Int64
    /// The weights read to produce one token of text: the download without image and audio encoders
    /// and without per-layer embedding tables.
    public let languageWeightBytes: Int64
    public let minimumMemoryBytes: Int64
    public let contextTokens: Int
    public let license: ModelLicense
    /// Language codes the publisher lists on the model card; empty when it lists none.
    public let languages: [String]
    public let strengths: [ModelStrength]
    public let summaryKey: String
    public let benchmark: ModelBenchmark
    /// At most one measurement per device.
    public let publishedSpeeds: [PublishedSpeed]
}

public struct ModelLicense: Sendable, Equatable, Decodable {
    public enum Terms: String, Sendable, Decodable {
        /// Apache 2.0 or MIT: no restriction on use.
        case permissive
        /// Use is allowed under conditions the user must read, such as an acceptable use policy or a revenue cap.
        case conditional
    }

    public let name: String
    public let url: URL
    public let terms: Terms
}

public enum ModelStrength: String, Sendable, Decodable, CaseIterable {
    case general, reasoning, multilingual, code, fast
}

/// Figures measured on one machine; `Catalog.benchmark` says where and when.
public struct ModelBenchmark: Sendable, Equatable, Decodable {
    public let qualityPassed: Int
    public let qualityTotal: Int
    public let tokensPerSecond: Double
    public let peakMemoryBytes: Int64

    public var qualityFraction: Double { Double(qualityPassed) / Double(qualityTotal) }
}
