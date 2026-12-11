public enum EngineChoice: Hashable, Sendable, Codable {
    case appleIntelligence
    case mlx(modelID: String)
}

public enum GenerationEvent: Sendable, Equatable {
    case textDelta(String)
    /// `tokensPerSecond` is nil when the engine does not measure it.
    case finished(tokensPerSecond: Double?)
}

public enum InferenceFailure: Error, Sendable, Equatable {
    case modelUnavailable(ModelUnavailableReason)
    case contextWindowExceeded
    case refused
    case unsupportedLanguage
    case engine(description: String)
}

public enum ModelUnavailableReason: Sendable, Equatable {
    case deviceNotEligible
    case appleIntelligenceDisabled
    case modelNotReady
    case notDownloaded
}

public protocol InferenceEngine: Sendable {
    /// `turns` is the whole conversation and ends with the user turn to answer.
    /// The stream throws `InferenceFailure`. Cancelling the consuming task stops generation.
    func streamReply(
        to turns: [ChatTurn],
        instructions: String,
        style: ReplyStyle
    ) -> AsyncThrowingStream<GenerationEvent, any Error>
}

public extension InferenceEngine {
    /// The whole reply as one string. Throws `InferenceFailure`, or `CancellationError` when the caller was cancelled
    /// before the reply ended.
    func wholeReply(to turns: [ChatTurn], instructions: String, style: ReplyStyle) async throws -> String {
        var reply = ""
        do {
            for try await event in streamReply(to: turns, instructions: instructions, style: style) {
                if case let .textDelta(delta) = event { reply += delta }
            }
        } catch {
            throw InferenceFailure(wrapping: error)
        }
        try Task.checkCancellation()
        return reply
    }
}
