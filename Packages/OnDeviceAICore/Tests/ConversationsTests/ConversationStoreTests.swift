@testable import Conversations
import Foundation
import Inference
import SwiftData
import Testing

private typealias Attachment = Inference.Attachment

@MainActor
private func makeStore() throws -> (ConversationStore, ModelContext) {
    let container = try ModelContainer(
        for: Conversation.self,
        configurations: ModelConfiguration(isStoredInMemoryOnly: true)
    )
    let context = ModelContext(container)
    return (ConversationStore(context: context), context)
}

private let exchange = [
    ChatTurn(role: .user, text: "What is a monad?"),
    ChatTurn(role: .assistant, text: "A monoid in the category of endofunctors."),
]

@MainActor
@Test("Saved turns come back in order with their ids and roles")
func savedTurnsRoundTrip() throws {
    let (store, _) = try makeStore()
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: conversation, engine: .appleIntelligence)
    #expect(try conversation.turns == exchange)
}

@MainActor
@Test("The title comes from the first user turn and is not rewritten by later saves")
func titleIsDerivedOnce() throws {
    let (store, _) = try makeStore()
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: conversation, engine: .appleIntelligence)
    try store.save(
        turns: exchange + [ChatTurn(role: .user, text: "Another question")],
        of: conversation,
        engine: .appleIntelligence
    )
    #expect(conversation.title == "What is a monad?")
    #expect(try conversation.turns.count == 3)
}

@MainActor
@Test("The engine is stored and updated")
func engineIsStored() throws {
    let (store, _) = try makeStore()
    let model = EngineChoice.mlx(modelID: "mlx-community/example")
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: conversation, engine: model)
    #expect(conversation.engine == model)
}

@MainActor
@Test("An engine whose id holds a colon or slash survives a save and a fetch")
func awkwardEngineIDRoundTrips() throws {
    let (store, context) = try makeStore()
    let model = EngineChoice.mlx(modelID: "org/na:me")
    let conversation = store.create(engine: model)
    try store.save(turns: exchange, of: conversation, engine: model)
    let fetched = try context.fetch(FetchDescriptor<Conversation>())
    #expect(fetched.first?.engine == model)
}

@MainActor
@Test("Search ignores case and accents")
func searchIsLocalized() throws {
    let (store, _) = try makeStore()
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(
        turns: [ChatTurn(role: .user, text: "Recette de Crêpes")],
        of: conversation,
        engine: .appleIntelligence
    )
    #expect(try store.search("crepes").count == 1)
}

@MainActor
@Test("Search matches titles and message text and ignores blank queries")
func searchMatchesTitleAndText() throws {
    let (store, _) = try makeStore()
    let first = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: first, engine: .appleIntelligence)
    let second = store.create(engine: .appleIntelligence)
    try store.save(turns: [ChatTurn(role: .user, text: "Recipe for crepes")], of: second, engine: .appleIntelligence)

    #expect(try store.search("crepes").map(\.id) == [second.id])
    #expect(try store.search("endofunctors").map(\.id) == [first.id])
    #expect(try store.search("  ").count == 2)
    #expect(try store.search("zzz").isEmpty)
}

@MainActor
@Test("Search returns the most recently updated conversation first")
func searchSortsNewestFirst() throws {
    let (store, _) = try makeStore()
    let older = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: older, engine: .appleIntelligence)
    let newer = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: newer, engine: .appleIntelligence)
    #expect(try store.search("").map(\.id) == [newer.id, older.id])
}

@MainActor
@Test("Deleting a conversation removes its messages")
func deleteCascadesToMessages() throws {
    let (store, context) = try makeStore()
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: conversation, engine: .appleIntelligence)
    try store.delete(conversation)
    #expect(try context.fetch(FetchDescriptor<Conversation>()).isEmpty)
    #expect(try context.fetch(FetchDescriptor<StoredMessage>()).isEmpty)
}

@MainActor
@Test("Delete all empties the store")
func deleteAllEmptiesStore() throws {
    let (store, context) = try makeStore()
    for _ in 0 ..< 3 {
        try store.save(turns: exchange, of: store.create(engine: .appleIntelligence), engine: .appleIntelligence)
    }
    try store.deleteAll()
    #expect(try context.fetch(FetchDescriptor<Conversation>()).isEmpty)
    #expect(try context.fetch(FetchDescriptor<StoredMessage>()).isEmpty)
}

@MainActor
@Test("Attachments are saved with their turn and come back whole")
func attachmentsRoundTrip() throws {
    let (store, _) = try makeStore()
    let attachment = Attachment(
        name: "notes.pdf",
        kind: .pdf,
        text: "Page one",
        truncation: .pages(read: 1, of: 300)
    )
    let turns = [ChatTurn(role: .user, text: "", attachments: [attachment]), ChatTurn(role: .assistant, text: "Done")]
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(turns: turns, of: conversation, engine: .appleIntelligence)
    #expect(try conversation.turns == turns)
    #expect(conversation.title == "notes.pdf")
}

@MainActor
@Test("A turn without attachments stores nothing extra")
func plainTurnHasNoAttachments() throws {
    let (store, _) = try makeStore()
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: conversation, engine: .appleIntelligence)
    #expect(try conversation.turns.allSatisfy { $0.attachments.isEmpty })
}

@MainActor
@Test("Attachments that cannot be decoded make the conversation fail to load instead of vanishing")
func corruptAttachmentsFailLoudly() throws {
    let (store, _) = try makeStore()
    let note = Attachment(name: "a.txt", kind: .text, text: "Body")
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(
        turns: [ChatTurn(role: .user, text: "Hi", attachments: [note])],
        of: conversation,
        engine: .appleIntelligence
    )
    conversation.messages[0].attachmentsData = Data("not json".utf8)
    #expect(throws: DecodingError.self) { try conversation.turns }
}

@MainActor
@Test("Saving again keeps the stored messages it already has and only adds the new ones")
func savingAddsOnlyMissingTurns() throws {
    let (store, context) = try makeStore()
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: conversation, engine: .appleIntelligence)
    let before = try context.fetch(FetchDescriptor<StoredMessage>()).map(\.persistentModelID)
    let more = exchange + [ChatTurn(role: .user, text: "And then?")]
    try store.save(turns: more, of: conversation, engine: .appleIntelligence)
    let after = try context.fetch(FetchDescriptor<StoredMessage>()).map(\.persistentModelID)
    #expect(Set(before).isSubset(of: Set(after)))
    #expect(after.count == 3)
    #expect(try conversation.turns == more)
}

@MainActor
@Test("An edit that truncates the conversation removes the turns after it and rewrites the edited one")
func savingAfterAnEditTruncates() throws {
    let (store, context) = try makeStore()
    let conversation = store.create(engine: .appleIntelligence)
    let turns = exchange + [ChatTurn(role: .user, text: "Three"), ChatTurn(role: .assistant, text: "Four")]
    try store.save(turns: turns, of: conversation, engine: .appleIntelligence)
    var edited = turns[2]
    edited.text = "Three, reworded"
    let after = Array(turns[..<2]) + [edited]
    try store.save(turns: after, of: conversation, engine: .appleIntelligence)
    #expect(try conversation.turns == after)
    #expect(try context.fetch(FetchDescriptor<StoredMessage>()).count == 3)
}

@MainActor
@Test("Saving an unchanged conversation does not bump its date")
func savingUnchangedKeepsTheDate() throws {
    let (store, _) = try makeStore()
    let conversation = store.create(engine: .appleIntelligence)
    try store.save(turns: exchange, of: conversation, engine: .appleIntelligence)
    let saved = conversation.updatedAt
    try store.save(turns: exchange, of: conversation, engine: .appleIntelligence)
    #expect(conversation.updatedAt == saved)
}
