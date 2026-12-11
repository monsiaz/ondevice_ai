import Foundation
import Inference
import SwiftData

@MainActor
public struct ConversationStore {
    private let context: ModelContext

    public init(context: ModelContext) {
        self.context = context
    }

    @discardableResult
    public func create(engine: EngineChoice) -> Conversation {
        let conversation = Conversation(engine: engine)
        context.insert(conversation)
        return conversation
    }

    public func save(turns: [ChatTurn], of conversation: Conversation, engine: EngineChoice) throws {
        let stored = conversation.messages.sorted { $0.position < $1.position }
        let kept = zip(stored, turns).prefix { $0.matches($1) }.count
        let changed = kept < stored.count || kept < turns.count || conversation.engine != engine
        if kept < stored.count || kept < turns.count {
            for stale in stored[kept...] {
                context.delete(stale)
            }
            let added = try turns.enumerated().dropFirst(kept).map { try StoredMessage(turn: $1, position: $0) }
            conversation.messages = Array(stored[..<kept]) + added
        }
        guard changed else { return }
        conversation.engine = engine
        conversation.updatedAt = .now
        if conversation.title.isEmpty {
            conversation.title = deriveTitle(from: turns)
        }
        try context.save()
    }

    public func delete(_ conversation: Conversation) throws {
        context.delete(conversation)
        try context.save()
    }

    public func deleteAll() throws {
        for conversation in try context.fetch(FetchDescriptor<Conversation>()) {
            context.delete(conversation)
        }
        try context.save()
    }

    public func search(_ query: String) throws -> [Conversation] {
        let needle = query.trimmingCharacters(in: .whitespacesAndNewlines)
        let matching = #Predicate<Conversation> { conversation in
            needle.isEmpty
                || conversation.title.localizedStandardContains(needle)
                || conversation.messages.contains { $0.text.localizedStandardContains(needle) }
        }
        let newestFirst = [SortDescriptor(\Conversation.updatedAt, order: .reverse)]
        return try context.fetch(FetchDescriptor(predicate: matching, sortBy: newestFirst))
    }
}
