import Foundation
import Inference
import SwiftData

@Model
public final class Conversation {
    @Attribute(.unique) public var id: UUID
    public var title: String
    public var createdAt: Date
    public var updatedAt: Date
    var engineStorage: String

    @Relationship(deleteRule: .cascade, inverse: \StoredMessage.conversation)
    var messages: [StoredMessage] = []

    public init(engine: EngineChoice) {
        let now = Date.now
        id = UUID()
        title = ""
        createdAt = now
        updatedAt = now
        engineStorage = engine.storageValue
    }

    public var engine: EngineChoice {
        get { EngineChoice(storageValue: engineStorage) ?? .appleIntelligence }
        set { engineStorage = newValue.storageValue }
    }

    public var turns: [ChatTurn] {
        get throws {
            try messages.sorted { $0.position < $1.position }.map { try $0.turn }
        }
    }
}
