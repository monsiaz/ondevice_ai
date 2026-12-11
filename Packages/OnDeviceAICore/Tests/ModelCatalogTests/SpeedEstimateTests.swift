import Foundation
import ModelCatalog
import Testing

struct SpeedEstimateTests {
    private static let published = """
    [{"device": "iPhone 16", "tokensPerSecond": 31.4, "source": "edge-llm-bench",
      "url": "https://github.com/john-rocky/edge-llm-bench"}]
    """

    private func catalog(chip: String, publishedSpeeds: String, weightBytes: Int64) throws -> Catalog {
        let model = ModelFixture(
            downloadBytes: weightBytes,
            languageWeightBytes: weightBytes,
            publishedSpeeds: publishedSpeeds
        ).json
        return try decodeCatalog(CatalogFixture(models: [model], chips: [chip]).data)
    }

    private func speed(
        chip: String,
        publishedSpeeds: String = "[]",
        weightBytes: Int64 = 2_000_000_000
    ) throws -> SpeedFigure {
        let catalog = try catalog(chip: chip, publishedSpeeds: publishedSpeeds, weightBytes: weightBytes)
        return try catalog.speed(of: #require(catalog.models.first), on: #require(catalog.devices.first))
    }

    private static let estimatedChip = """
    {"name": "A18", "speed": {"millisecondsPerGigabyte": 15, "interceptMilliseconds": 2, "basis": "measured", "smallestWeightBytes": 300000000, "largestWeightBytes": 3000000000}}
    """

    @Test func `the time per token is the intercept plus the time per gigabyte of language weights`() throws {
        // 2 GB of weights at 15 ms per GB, plus 2 ms: 32 ms per token.
        #expect(try speed(chip: Self.estimatedChip) == .estimated(tokensPerSecond: 1000 / 32))
    }

    @Test func `a measurement published for the device comes before the estimate of its chip`() throws {
        guard case let .measured(published) = try speed(chip: Self.estimatedChip, publishedSpeeds: Self.published)
        else {
            Issue.record("expected the published measurement")
            return
        }
        #expect(published.tokensPerSecond == 31.4)
        #expect(published.source == "edge-llm-bench")
    }

    @Test func `a measurement published for another device does not count`() throws {
        let elsewhere = Self.published.replacing("iPhone 16", with: "iPhone 17 Pro")
        #expect(try speed(chip: Self.estimatedChip, publishedSpeeds: elsewhere) ==
            .estimated(tokensPerSecond: 1000 / 32))
    }

    @Test func `a model lighter or heavier than those the line was fitted on gets no estimate`() throws {
        #expect(try speed(chip: Self.estimatedChip, weightBytes: 200_000_000) == .unknown)
        #expect(try speed(chip: Self.estimatedChip, weightBytes: 3_000_000_001) == .unknown)
    }

    @Test func `a chip without estimate and a model nobody measured there give no figure`() throws {
        #expect(try speed(chip: #"{"name": "A18"}"#) == .unknown)
    }

    @Test func `a device is found by its hardware identifier and gives its chip`() throws {
        let catalog = try decodeCatalog(CatalogFixture().data)
        let device = try #require(catalog.device(identifiedBy: "iPhone17,3"))
        #expect(catalog.chip(of: device)?.name == "A18")
        #expect(catalog.device(identifiedBy: "iPhone1,1") == nil)
    }
}
