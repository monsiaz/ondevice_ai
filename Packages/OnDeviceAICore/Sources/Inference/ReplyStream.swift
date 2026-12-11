public extension AsyncThrowingStream where Element == GenerationEvent, Failure == any Error {
    /// A reply fed by `produce`. Cancelling the consumer cancels `produce`; a cancelled run ends the stream without an
    /// error, and any other error reaches the consumer as the `InferenceFailure` that `failure` makes of it.
    static func reply(
        mappingErrorsWith failure: @escaping @Sendable (any Error)
            -> InferenceFailure = { InferenceFailure(wrapping: $0) },
        producing produce: @escaping @Sendable (Continuation) async throws -> Void
    ) -> Self {
        let (stream, continuation) = makeStream()
        let task = Task {
            do {
                try await produce(continuation)
                continuation.finish()
            } catch is CancellationError {
                continuation.finish()
            } catch {
                continuation.finish(throwing: Task.isCancelled ? nil : failure(error))
            }
        }
        continuation.onTermination = { _ in task.cancel() }
        return stream
    }
}
