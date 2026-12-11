public struct EngineAvailability: Equatable, Sendable {
    public let appleIntelligenceAvailable: Bool
    public let downloadedModelIDs: [String]

    public init(appleIntelligenceAvailable: Bool, downloadedModelIDs: [String]) {
        self.appleIntelligenceAvailable = appleIntelligenceAvailable
        self.downloadedModelIDs = downloadedModelIDs
    }

    public var needsModel: Bool { !appleIntelligenceAvailable && downloadedModelIDs.isEmpty }

    public func isUsable(_ choice: EngineChoice) -> Bool {
        switch choice {
        case .appleIntelligence: appleIntelligenceAvailable
        case let .mlx(modelID): downloadedModelIDs.contains(modelID)
        }
    }

    /// The first downloaded model wins over Apple Intelligence; with neither, the choice is kept.
    public func replacement(for choice: EngineChoice) -> EngineChoice {
        if isUsable(choice) { return choice }
        if let first = downloadedModelIDs.first { return .mlx(modelID: first) }
        return appleIntelligenceAvailable ? .appleIntelligence : choice
    }

    /// The engine a task can run on: `choice` or its replacement, nil when nothing can answer.
    public func usableEngine(for choice: EngineChoice) -> EngineChoice? {
        let engine = replacement(for: choice)
        return isUsable(engine) ? engine : nil
    }
}
