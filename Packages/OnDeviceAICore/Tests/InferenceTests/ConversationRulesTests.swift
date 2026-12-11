import Foundation
import Inference
import Testing

struct ConversationRulesTests {
    private let question = ChatTurn(role: .user, text: "Hi")
    private let answer = ChatTurn(role: .assistant, text: "Hello")

    @Test func `the pending question is the trailing user turn`() throws {
        #expect(try [answer, question].pendingQuestion() == question)
    }

    @Test func `a conversation ending with an assistant turn has no pending question`() {
        #expect(throws: InferenceFailure.self) { try [question, answer].pendingQuestion() }
    }

    @Test func `an empty conversation has no pending question`() {
        #expect(throws: InferenceFailure.self) { try [ChatTurn]().pendingQuestion() }
    }

    @Test func `turns with the same role and text match whatever their ids`() {
        let copy = ChatTurn(role: .user, text: "Hi")
        #expect([question].hasSameMessages(as: [copy]))
    }

    @Test func `a different text or a different length does not match`() {
        #expect(![question].hasSameMessages(as: [ChatTurn(role: .user, text: "Bye")]))
        #expect(![question].hasSameMessages(as: [question, answer]))
    }

    @Test func `an inference failure is wrapped as itself`() {
        let failure = InferenceFailure.refused
        #expect(InferenceFailure(wrapping: failure) == .refused)
    }

    @Test func `any other error becomes an engine failure with its description`() {
        struct Broken: LocalizedError { var errorDescription: String? { "broken" } }
        #expect(InferenceFailure(wrapping: Broken()) == .engine(description: "broken"))
    }
}
