import Foundation
import ModelCatalog
import Testing

struct CatalogDecodingTests {
    private func failure(model: ModelFixture) -> CatalogDecodingFailure? {
        CatalogFixture(models: [model.json]).failure
    }

    @Test func `a valid catalog decodes its models devices and benchmark provenance`() throws {
        let catalog = try decodeCatalog(CatalogFixture().data)
        let model = try #require(catalog.models.first)
        #expect(model.id == "mlx-community/Qwen3-4B-4bit")
        #expect(model.family == "Qwen")
        #expect(model.contextTokens == 40960)
        #expect(model.license.terms == .permissive)
        #expect(model.languages == ["en", "fr"])
        #expect(model.strengths == [.general, .reasoning])
        #expect(model.benchmark.qualityPassed == 27)
        #expect(model.benchmark.tokensPerSecond == 108.6)
        #expect(catalog.devices.map(\.name) == ["iPhone 16"])
        #expect(catalog.benchmark.chip == "Apple M5 Max")
    }

    @Test func `a catalog without models is rejected`() {
        #expect(CatalogFixture(models: []).failure == .emptyCatalog)
    }

    @Test func `a catalog without devices is rejected`() {
        #expect(CatalogFixture(devices: []).failure == .noDevice)
    }

    @Test func `JSON that is not a catalog is reported as malformed`() {
        #expect(throws: CatalogDecodingFailure.self) { try decodeCatalog(Data("[]".utf8)) }
    }

    @Test func `a missing field is reported as malformed`() {
        guard case .malformedJSON = CatalogFixture(models: [#"{"id": "a/b"}"#]).failure else {
            Issue.record("expected malformedJSON")
            return
        }
    }

    @Test func `a strength the app does not know is reported as malformed`() {
        guard case .malformedJSON = failure(model: ModelFixture(strengths: #"["vision"]"#)) else {
            Issue.record("expected malformedJSON")
            return
        }
    }

    @Test func `two entries with the same id are rejected`() {
        let fixture = CatalogFixture(models: [ModelFixture().json, ModelFixture().json])
        #expect(fixture.failure == .duplicateID("mlx-community/Qwen3-4B-4bit"))
    }

    @Test(arguments: ["no-slash", "/name", "owner/", "a/b/c", "owner/na me", "", "owner/näme"])
    func `an id that is not owner slash name is rejected`(id: String) {
        #expect(failure(model: ModelFixture(id: id)) == .invalidID(id))
    }

    @Test(arguments: [".", "..", "../x", "a..b", "x/.", "x/..", "x/a..b", "../.."])
    func `an id with a dot segment or a double dot is rejected`(id: String) {
        #expect(failure(model: ModelFixture(id: id)) == .invalidID(id))
    }

    @Test func `ids with dots dashes and underscores are accepted`() {
        #expect(failure(model: ModelFixture(id: "LiquidAI/LFM2.5-2.6B_MLX")) == nil)
    }

    @Test(arguments: [0, -5] as [Int64])
    func `a download size that is not positive is rejected`(bytes: Int64) {
        let id = "mlx-community/Qwen3-4B-4bit"
        #expect(failure(model: ModelFixture(downloadBytes: bytes)) == .nonPositiveSize(modelID: id))
    }

    @Test(arguments: [0, -5] as [Int64])
    func `a memory requirement that is not positive is rejected`(bytes: Int64) {
        let id = "mlx-community/Qwen3-4B-4bit"
        #expect(failure(model: ModelFixture(minimumMemoryBytes: bytes)) == .nonPositiveSize(modelID: id))
    }

    @Test func `a context length that is not positive is rejected`() {
        let id = "mlx-community/Qwen3-4B-4bit"
        #expect(failure(model: ModelFixture(contextTokens: 0)) == .invalidContext(modelID: id))
    }

    @Test func `a model without any strength is rejected`() {
        let id = "mlx-community/Qwen3-4B-4bit"
        #expect(failure(model: ModelFixture(strengths: "[]")) == .noStrength(modelID: id))
    }

    @Test func `a license link that is not https is rejected`() {
        let id = "mlx-community/Qwen3-4B-4bit"
        #expect(failure(model: ModelFixture(licenseURL: "http://example.com/l")) == .insecureLicenseURL(modelID: id))
    }

    @Test func `a quality score above its total is rejected`() {
        let id = "mlx-community/Qwen3-4B-4bit"
        #expect(failure(model: ModelFixture(qualityPassed: 31)) == .invalidBenchmark(modelID: id))
    }

    @Test func `a quality check without questions is rejected`() {
        let id = "mlx-community/Qwen3-4B-4bit"
        #expect(failure(model: ModelFixture(qualityPassed: 0, qualityTotal: 0)) == .invalidBenchmark(modelID: id))
    }

    @Test func `a speed that is not positive is rejected`() {
        let id = "mlx-community/Qwen3-4B-4bit"
        #expect(failure(model: ModelFixture(tokensPerSecond: 0)) == .invalidBenchmark(modelID: id))
    }

    @Test func `a benchmark day that is not a date is rejected`() {
        #expect(CatalogFixture(day: "last week").failure == .invalidBenchmarkDay("last week"))
    }

    @Test func `two devices with the same name are rejected`() {
        let fixture = CatalogFixture(devices: [DeviceFixture().json, DeviceFixture(identifiers: "[]").json])
        #expect(fixture.failure == .duplicateDevice("iPhone 16"))
    }

    @Test func `two devices sharing a hardware identifier are rejected`() {
        let fixture = CatalogFixture(devices: [DeviceFixture().json, DeviceFixture(name: "iPhone 16 Plus").json])
        #expect(fixture.failure == .duplicateDevice("iPhone17,3"))
    }

    @Test func `a device without memory is rejected`() {
        #expect(CatalogFixture(devices: [DeviceFixture(memoryGB: 0).json]).failure == .invalidDevice("iPhone 16"))
    }

    @Test func `a device whose chip is not listed is rejected`() {
        #expect(CatalogFixture(devices: [DeviceFixture(chip: "A99").json]).failure == .invalidDevice("iPhone 16"))
    }

    @Test func `a chip listed twice is rejected`() {
        let chip = #"{"name": "A18"}"#
        #expect(CatalogFixture(chips: [chip, chip]).failure == .duplicateChip)
    }

    @Test func `a speed estimate with a time per gigabyte that is not positive is rejected`() {
        let chip = #"{"name": "A18", "speed": {"millisecondsPerGigabyte": 0, "interceptMilliseconds": 1, "basis": "measured", "smallestWeightBytes": 300000000, "largestWeightBytes": 3000000000}}"#
        #expect(CatalogFixture(chips: [chip]).failure == .invalidChip("A18"))
    }

    @Test func `a speed estimate with a negative fixed time is rejected`() {
        let chip = #"{"name": "A18", "speed": {"millisecondsPerGigabyte": 9, "interceptMilliseconds": -1, "basis": "measured", "smallestWeightBytes": 300000000, "largestWeightBytes": 3000000000}}"#
        #expect(CatalogFixture(chips: [chip]).failure == .invalidChip("A18"))
    }

    @Test func `language weights larger than the download are rejected`() {
        let model = ModelFixture(downloadBytes: 1000, languageWeightBytes: 1001).json
        #expect(CatalogFixture(models: [model]).failure == .nonPositiveSize(modelID: "mlx-community/Qwen3-4B-4bit"))
    }

    @Test func `two published speeds for one device are rejected`() {
        let speed = #"{"device": "iPhone 16", "tokensPerSecond": 30, "source": "s", "url": "https://example.com"}"#
        let model = ModelFixture(publishedSpeeds: "[\(speed), \(speed)]").json
        #expect(CatalogFixture(models: [model])
            .failure == .invalidPublishedSpeed(modelID: "mlx-community/Qwen3-4B-4bit"))
    }
}
