import Foundation
import SwiftData

public enum SavedPromptError: Error, Equatable {
    case emptyText
    case limitReached
}

@MainActor
public struct SavedPromptStore {
    public static let limit = 10

    private let context: ModelContext

    public init(context: ModelContext) {
        self.context = context
    }

    public func all() throws -> [SavedPrompt] {
        try context.fetch(FetchDescriptor(sortBy: [SortDescriptor(\SavedPrompt.position)]))
    }

    /// An empty title is derived from the first line of the text.
    @discardableResult
    public func add(title: String, text: String) throws -> SavedPrompt {
        let existing = try all()
        guard existing.count < Self.limit else { throw SavedPromptError.limitReached }
        let (title, text) = try cleaned(title: title, text: text)
        let prompt = SavedPrompt(title: title, text: text, position: (existing.last?.position ?? -1) + 1)
        context.insert(prompt)
        try context.save()
        return prompt
    }

    public func update(_ prompt: SavedPrompt, title: String, text: String) throws {
        (prompt.title, prompt.text) = try cleaned(title: title, text: text)
        try context.save()
    }

    public func delete(_ prompt: SavedPrompt) throws {
        context.delete(prompt)
        try context.save()
        for (position, remaining) in try all().enumerated() { remaining.position = position }
        try context.save()
    }

    public func move(from source: IndexSet, to destination: Int) throws {
        let current = try all()
        let moving = source.map { current[$0] }
        var ordered = current.enumerated().filter { !source.contains($0.offset) }.map(\.element)
        ordered.insert(contentsOf: moving, at: destination - source.count { $0 < destination })
        for (position, prompt) in ordered.enumerated() { prompt.position = position }
        try context.save()
    }

    private func cleaned(title: String, text: String) throws -> (String, String) {
        let body = text.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !body.isEmpty else { throw SavedPromptError.emptyText }
        let heading = title.trimmingCharacters(in: .whitespacesAndNewlines)
        return (heading.isEmpty ? deriveTitle(from: body) : heading, body)
    }
}
