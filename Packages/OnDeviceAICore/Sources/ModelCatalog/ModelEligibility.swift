public enum ModelEligibility: Sendable, Equatable {
    case eligible
    case insufficientMemory(requiredBytes: Int64)
}

public func decideEligibility(of model: CatalogModel, deviceMemoryBytes: Int64) -> ModelEligibility {
    guard deviceMemoryBytes >= model.minimumMemoryBytes else {
        return .insufficientMemory(requiredBytes: model.minimumMemoryBytes)
    }
    return .eligible
}
