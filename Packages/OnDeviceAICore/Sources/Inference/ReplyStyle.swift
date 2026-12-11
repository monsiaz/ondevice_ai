public enum ReplyStyle: String, Sendable, CaseIterable {
    case precise, balanced, creative

    /// nil keeps the sampling temperature the model ships with.
    public var temperature: Double? {
        switch self {
        case .precise: 0.2
        case .balanced: nil
        case .creative: 1
        }
    }
}
