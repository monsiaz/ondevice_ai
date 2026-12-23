import Observation

public protocol ReplyGenerator: Sendable {
    func reply(to turns: [ChatTurn]) -> AsyncThrowingStream<String, Error>
}

public struct ChatTurn: Sendable, Equatable {
    public enum Role: Sendable { case person, model }

    public let role: Role
    public var text: String

    public init(role: Role, text: String) {
        self.role = role
        self.text = text
    }
}

@MainActor
@Observable
public final class ChatViewModel {
    public private(set) var turns: [ChatTurn] = []
    public private(set) var isGenerating = false
    public private(set) var failure: String?

    private let generator: any ReplyGenerator
    private var generation: Task<Void, Never>?

    public init(generator: any ReplyGenerator) {
        self.generator = generator
    }

    public func send(_ question: String) {
        guard !isGenerating else { return }
        turns.append(ChatTurn(role: .person, text: question))
        let asked = turns
        turns.append(ChatTurn(role: .model, text: ""))
        isGenerating = true
        failure = nil

        generation = Task {
            do {
                for try await piece in generator.reply(to: asked) {
                    turns[turns.count - 1].text += piece
                }
            } catch is CancellationError {
            } catch {
                failure = String(describing: error)
            }
            if turns.last?.text.isEmpty == true {
                turns.removeLast()
            }
            isGenerating = false
        }
    }

    /// What the model wrote before the stop stays in the conversation.
    public func stop() {
        generation?.cancel()
    }

    public func waitUntilIdle() async {
        await generation?.value
    }
}
