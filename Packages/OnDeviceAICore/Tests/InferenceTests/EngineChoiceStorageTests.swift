import Inference
import Testing

struct EngineChoiceStorageTests {
    @Test func `the stored strings are stable`() {
        #expect(EngineChoice.appleIntelligence.storageValue == "apple")
        #expect(EngineChoice.mlx(modelID: "org/name").storageValue == "mlx:org/name")
    }

    @Test(arguments: [
        EngineChoice.appleIntelligence,
        .mlx(modelID: "mlx-community/Qwen3-4B-4bit"),
        .mlx(modelID: "odd:id/with:colons"),
    ])
    func `a choice survives a round trip`(choice: EngineChoice) {
        #expect(EngineChoice(storageValue: choice.storageValue) == choice)
    }

    @Test(arguments: ["", "mlx:", "gpt", "Apple", "mlx"])
    func `an unknown string is rejected`(value: String) {
        #expect(EngineChoice(storageValue: value) == nil)
    }
}
