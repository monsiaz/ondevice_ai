@testable import Conversations
import Inference
import Testing

@Test("A short single line is kept as is")
func shortLineIsKept() {
    #expect(deriveTitle(from: "Plan a trip to Lisbon") == "Plan a trip to Lisbon")
}

@Test("Only the first non-empty line is used and it is trimmed")
func firstNonEmptyLineIsUsed() {
    #expect(deriveTitle(from: "\n  \n   Summarise this text  \nsecond line") == "Summarise this text")
}

@Test("A long line is cut on a word boundary within 50 characters")
func longLineIsCutOnWordBoundary() {
    let title = deriveTitle(from: "Explain how photosynthesis converts light into chemical energy in plants")
    #expect(title == "Explain how photosynthesis converts light into")
    #expect(title.count <= 50)
}

@Test("A cut that lands exactly before a space does not drop a word")
func cutBeforeSpaceKeepsWord() {
    let line = String(repeating: "a", count: 49) + "b " + "tail"
    #expect(deriveTitle(from: line) == String(repeating: "a", count: 49) + "b")
}

@Test("A single very long word is hard cut at 50 characters")
func longWordIsHardCut() {
    #expect(deriveTitle(from: String(repeating: "x", count: 80)).count == 50)
}

@Test("Blank input gives an empty title")
func blankInputGivesEmptyTitle() {
    #expect(deriveTitle(from: " \n\t ") == "")
    #expect(deriveTitle(from: "") == "")
}

@Test("A conversation is titled by its first user turn, or by its file when that turn has no words")
func conversationTitleFollowsTheFirstUserTurn() {
    let note = Attachment(name: "notes.txt", kind: .text, text: "Body")
    #expect(deriveTitle(from: [ChatTurn(role: .assistant, text: "Hello"), ChatTurn(role: .user, text: "Plan")]) ==
        "Plan")
    #expect(deriveTitle(from: [ChatTurn(role: .user, text: "", attachments: [note])]) == "notes.txt")
    #expect(deriveTitle(from: []) == "")
}
