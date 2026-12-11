import Foundation
import Inference
import Testing

struct WholeReplyTests {
    private struct Scripted: InferenceEngine {
        let script: @Sendable (AsyncThrowingStream<GenerationEvent, any Error>.Continuation) async throws -> Void

        func streamReply(to _: [ChatTurn], instructions _: String, style _: ReplyStyle)
            -> AsyncThrowingStream<GenerationEvent, any Error>
        {
            .reply(producing: script)
        }
    }

    private func reply(from engine: Scripted) async throws -> String {
        try await engine.wholeReply(to: [ChatTurn(role: .user, text: "q")], instructions: "", style: .balanced)
    }

    @Test func `the reply is the deltas joined, without the end marker`() async throws {
        let engine = Scripted { continuation in
            continuation.yield(.textDelta("Hel"))
            continuation.yield(.textDelta("lo"))
            continuation.yield(.finished(tokensPerSecond: 3))
        }
        #expect(try await reply(from: engine) == "Hello")
    }

    @Test func `a failure of the engine is thrown as an inference failure`() async {
        let engine = Scripted { _ in throw InferenceFailure.refused }
        await #expect(throws: InferenceFailure.refused) { try await reply(from: engine) }
    }

    @Test func `a cancelled caller gets a cancellation, not a truncated reply`() async {
        let engine = Scripted { continuation in
            continuation.yield(.textDelta("partial"))
            try await Task.sleep(for: .seconds(60))
        }
        let caller = Task { try await reply(from: engine) }
        caller.cancel()
        await #expect(throws: CancellationError.self) { try await caller.value }
    }
}
