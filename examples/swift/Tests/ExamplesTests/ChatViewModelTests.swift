import Testing
@testable import Examples

private struct ScriptedGenerator: ReplyGenerator {
    var pieces: [String]
    var failure: (any Error)?

    func reply(to turns: [ChatTurn]) -> AsyncThrowingStream<String, Error> {
        AsyncThrowingStream { continuation in
            pieces.forEach { continuation.yield($0) }
            continuation.finish(throwing: failure)
        }
    }
}

private struct EndlessGenerator: ReplyGenerator {
    func reply(to turns: [ChatTurn]) -> AsyncThrowingStream<String, Error> {
        AsyncThrowingStream { continuation in
            let writing = Task {
                while !Task.isCancelled {
                    continuation.yield("word ")
                    try? await Task.sleep(for: .milliseconds(1))
                }
                continuation.finish(throwing: CancellationError())
            }
            continuation.onTermination = { _ in writing.cancel() }
        }
    }
}

private struct OutOfMemory: Error {}

@MainActor
@Test func piecesAccumulateIntoOneModelTurn() async {
    let chat = ChatViewModel(generator: ScriptedGenerator(pieces: ["Par", "is", "."]))
    chat.send("Capital of France?")
    await chat.waitUntilIdle()

    #expect(chat.turns == [ChatTurn(role: .person, text: "Capital of France?"), ChatTurn(role: .model, text: "Paris.")])
    #expect(!chat.isGenerating)
}

@MainActor
@Test func aFailureBeforeTheFirstPieceLeavesNoEmptyTurn() async {
    let chat = ChatViewModel(generator: ScriptedGenerator(pieces: [], failure: OutOfMemory()))
    chat.send("Hello")
    await chat.waitUntilIdle()

    #expect(chat.turns.count == 1)
    #expect(chat.failure != nil)
}

@MainActor
@Test func stoppingKeepsWhatWasWritten() async throws {
    let chat = ChatViewModel(generator: EndlessGenerator())
    chat.send("Write forever")
    while chat.turns.last?.text.isEmpty != false {
        try await Task.sleep(for: .milliseconds(1))
    }
    chat.stop()
    await chat.waitUntilIdle()

    #expect(chat.turns.last?.text.hasPrefix("word ") == true)
    #expect(chat.failure == nil)
    #expect(!chat.isGenerating)
}
