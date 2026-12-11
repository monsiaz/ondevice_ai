import Foundation
import Inference
import SwiftData

@Model
final class StoredMessage {
    var id: UUID
    var role: ChatTurn.Role
    var text: String
    var position: Int
    var attachmentsData: Data?
    var conversation: Conversation?

    init(turn: ChatTurn, position: Int) throws {
        id = turn.id
        role = turn.role
        text = turn.text
        attachmentsData = turn.attachments.isEmpty ? nil : try JSONEncoder().encode(turn.attachments)
        self.position = position
    }

    func matches(_ turn: ChatTurn) -> Bool {
        id == turn.id && role == turn.role && text == turn.text && (attachmentsData == nil) == turn.attachments.isEmpty
    }

    var turn: ChatTurn {
        get throws {
            let attachments = try attachmentsData.map { try JSONDecoder().decode([Attachment].self, from: $0) }
            return ChatTurn(id: id, role: role, text: text, attachments: attachments ?? [])
        }
    }
}
