import Foundation
import Inference
import Testing

@Suite(.timeLimit(.minutes(1)))
struct ReplyStreamTests {
    private struct Boom: Error {}

    private func events(_ stream: AsyncThrowingStream<GenerationEvent, any Error>) async throws -> [GenerationEvent] {
        var events: [GenerationEvent] = []
        for try await event in stream { events.append(event) }
        return events
    }

    @Test func `the events the producer yields reach the consumer, then the stream ends`() async throws {
        let stream = AsyncThrowingStream<GenerationEvent, any Error>.reply { continuation in
            continuation.yield(.textDelta("a"))
            continuation.yield(.finished(tokensPerSecond: nil))
        }
        #expect(try await events(stream) == [.textDelta("a"), .finished(tokensPerSecond: nil)])
    }

    @Test func `a producer that stops because it was cancelled ends the stream without an error`() async throws {
        let stream = AsyncThrowingStream<GenerationEvent, any Error>.reply { continuation in
            continuation.yield(.textDelta("a"))
            throw CancellationError()
        }
        #expect(try await events(stream) == [.textDelta("a")])
    }

    @Test func `any other error reaches the consumer as an inference failure`() async {
        let stream = AsyncThrowingStream<GenerationEvent, any Error>.reply { _ in throw Boom() }
        await #expect(throws: InferenceFailure.self) { try await events(stream) }
    }

    @Test func `an inference failure keeps its case`() async {
        let stream = AsyncThrowingStream<GenerationEvent, any Error>.reply { _ in throw InferenceFailure.refused }
        await #expect(throws: InferenceFailure.refused) { try await events(stream) }
    }

    @Test func `the caller's mapping decides the failure`() async {
        let stream = AsyncThrowingStream<GenerationEvent, any Error>.reply(
            mappingErrorsWith: { _ in .unsupportedLanguage },
            producing: { _ in throw Boom() }
        )
        await #expect(throws: InferenceFailure.unsupportedLanguage) { try await events(stream) }
    }

    @Test func `cancelling the consumer cancels the producer`() async {
        let started = AsyncStream<Void>.makeStream()
        let cancelled = AsyncStream<Void>.makeStream()
        let stream = AsyncThrowingStream<GenerationEvent, any Error>.reply { _ in
            started.continuation.yield()
            do {
                try await Task.sleep(for: .seconds(60))
            } catch {
                cancelled.continuation.yield()
                throw error
            }
        }
        let consumer = Task { for try await _ in stream {} }
        var producerStarted = started.stream.makeAsyncIterator()
        await producerStarted.next()

        consumer.cancel()

        var producerCancelled = cancelled.stream.makeAsyncIterator()
        #expect(await producerCancelled.next() != nil)
    }
}
