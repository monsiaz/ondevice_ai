private let mlxPrefix = "mlx:"

public extension EngineChoice {
    init?(storageValue: String) {
        if storageValue == "apple" {
            self = .appleIntelligence
        } else if storageValue.hasPrefix(mlxPrefix), storageValue.count > mlxPrefix.count {
            self = .mlx(modelID: String(storageValue.dropFirst(mlxPrefix.count)))
        } else {
            return nil
        }
    }

    var storageValue: String {
        switch self {
        case .appleIntelligence: "apple"
        case let .mlx(modelID): mlxPrefix + modelID
        }
    }
}
