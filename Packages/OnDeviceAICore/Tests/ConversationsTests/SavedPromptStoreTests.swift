@testable import Conversations
import Foundation
import SwiftData
import Testing

@MainActor
private func makeStore() throws -> SavedPromptStore {
    let container = try ModelContainer(
        for: SavedPrompt.self,
        configurations: ModelConfiguration(isStoredInMemoryOnly: true)
    )
    return SavedPromptStore(context: ModelContext(container))
}

@MainActor
struct SavedPromptStoreTests {
    @Test func `prompts come back in the order they were added`() throws {
        let store = try makeStore()
        try store.add(title: "A", text: "first")
        try store.add(title: "B", text: "second")
        #expect(try store.all().map(\.title) == ["A", "B"])
    }

    @Test func `an empty title is taken from the first line of the text`() throws {
        let store = try makeStore()
        let prompt = try store.add(title: "  ", text: "Summarize this\nin three lines")
        #expect(prompt.title == "Summarize this")
        #expect(prompt.text == "Summarize this\nin three lines")
    }

    @Test func `a prompt with no text is refused`() throws {
        let store = try makeStore()
        #expect(throws: SavedPromptError.emptyText) { try store.add(title: "A", text: " \n") }
        #expect(try store.all().isEmpty)
    }

    @Test func `the list stops at the limit`() throws {
        let store = try makeStore()
        for index in 0 ..< SavedPromptStore.limit { try store.add(title: "", text: "p\(index)") }
        #expect(throws: SavedPromptError.limitReached) { try store.add(title: "", text: "one more") }
        #expect(try store.all().count == SavedPromptStore.limit)
    }

    @Test func `deleting closes the gap so a new prompt goes last`() throws {
        let store = try makeStore()
        let first = try store.add(title: "A", text: "a")
        try store.add(title: "B", text: "b")
        try store.delete(first)
        try store.add(title: "C", text: "c")
        #expect(try store.all().map(\.title) == ["B", "C"])
        #expect(try store.all().map(\.position) == [0, 1])
    }

    @Test func `moving a prompt reorders the list`() throws {
        let store = try makeStore()
        for title in ["A", "B", "C"] { try store.add(title: title, text: title) }
        try store.move(from: IndexSet(integer: 2), to: 0)
        #expect(try store.all().map(\.title) == ["C", "A", "B"])
    }

    @Test func `updating trims the text and keeps the position`() throws {
        let store = try makeStore()
        try store.add(title: "A", text: "a")
        let second = try store.add(title: "B", text: "b")
        try store.update(second, title: "B2", text: "  new  ")
        #expect(try store.all().map(\.text) == ["a", "new"])
        #expect(second.position == 1)
    }
}
