import Foundation

public struct ChatTurn: Identifiable, Sendable, Equatable {
    public enum Role: String, Sendable, Codable {
        case user
        case assistant
    }

    public let id: UUID
    public let role: Role
    public var text: String
    public var attachments: [Attachment]

    public init(id: UUID = UUID(), role: Role, text: String, attachments: [Attachment] = []) {
        self.id = id
        self.role = role
        self.text = text
        self.attachments = attachments
    }
}
