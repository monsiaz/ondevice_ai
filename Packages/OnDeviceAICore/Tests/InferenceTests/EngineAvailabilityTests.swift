import Inference
import Testing

struct EngineAvailabilityTests {
    @Test func `a usable choice is kept`() {
        let availability = EngineAvailability(appleIntelligenceAvailable: false, downloadedModelIDs: ["m"])
        #expect(availability.replacement(for: .mlx(modelID: "m")) == .mlx(modelID: "m"))
    }

    @Test func `unavailable Apple Intelligence falls back to the first downloaded model`() {
        let availability = EngineAvailability(appleIntelligenceAvailable: false, downloadedModelIDs: ["a", "b"])
        #expect(availability.replacement(for: .appleIntelligence) == .mlx(modelID: "a"))
    }

    @Test func `a deleted model falls back to Apple Intelligence when nothing is downloaded`() {
        let availability = EngineAvailability(appleIntelligenceAvailable: true, downloadedModelIDs: [])
        #expect(availability.replacement(for: .mlx(modelID: "gone")) == .appleIntelligence)
    }

    @Test func `with no usable engine the choice is kept and a model is needed`() {
        let availability = EngineAvailability(appleIntelligenceAvailable: false, downloadedModelIDs: [])
        #expect(availability.replacement(for: .appleIntelligence) == .appleIntelligence)
        #expect(availability.needsModel)
    }

    @Test func `no engine is usable without Apple Intelligence or a downloaded model`() {
        let availability = EngineAvailability(appleIntelligenceAvailable: false, downloadedModelIDs: [])
        #expect(availability.usableEngine(for: .mlx(modelID: "gone")) == nil)
    }

    @Test func `a stored choice that is not usable gives way to the first downloaded model`() {
        let availability = EngineAvailability(appleIntelligenceAvailable: true, downloadedModelIDs: ["a"])
        #expect(availability.usableEngine(for: .mlx(modelID: "gone")) == .mlx(modelID: "a"))
    }
}
