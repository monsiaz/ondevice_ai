import Foundation

/// Text pulled out of a file or a photo on the device.
public struct Attachment: Identifiable, Sendable, Equatable, Codable {
    public enum Kind: String, Sendable, Codable {
        case text
        case pdf
        case photo
    }

    /// What was dropped to fit. `of` is nil when the source was too large to be measured.
    public enum Truncation: Sendable, Equatable, Codable {
        case pages(read: Int, of: Int)
        case characters(kept: Int, of: Int?)
    }

    public let id: UUID
    public let name: String
    public let kind: Kind
    public let text: String
    public let truncation: Truncation?

    public init(id: UUID = UUID(), name: String, kind: Kind, text: String, truncation: Truncation? = nil) {
        self.id = id
        self.name = name
        self.kind = kind
        self.text = text
        self.truncation = truncation
    }
}
