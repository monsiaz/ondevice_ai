import Foundation
import SwiftData

@Model
public final class SavedPrompt {
    @Attribute(.unique) public var id: UUID
    public var title: String
    public var text: String
    public var position: Int

    public init(title: String, text: String, position: Int) {
        id = UUID()
        self.title = title
        self.text = text
        self.position = position
    }
}
