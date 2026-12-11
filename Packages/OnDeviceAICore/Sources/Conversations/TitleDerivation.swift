import Inference

private let maximumTitleLength = 50

/// The title of a conversation: its first user turn, or the name of that turn's file when it has no words.
public func deriveTitle(from turns: [ChatTurn]) -> String {
    guard let first = turns.first(where: { $0.role == .user }) else { return "" }
    return deriveTitle(from: first.text.isEmpty ? first.attachments.first?.name ?? "" : first.text)
}

public func deriveTitle(from firstUserText: String) -> String {
    let firstLine = firstUserText
        .split(whereSeparator: \.isNewline)
        .map { $0.trimmingWhitespace() }
        .first { !$0.isEmpty } ?? ""
    guard firstLine.count > maximumTitleLength else { return firstLine }

    let capped = firstLine.prefix(maximumTitleLength)
    if firstLine[capped.endIndex].isWhitespace {
        return String(capped)
    }
    guard let lastSpace = capped.lastIndex(where: \.isWhitespace) else { return String(capped) }
    return String(capped[..<lastSpace]).trimmingWhitespace()
}

private extension StringProtocol {
    func trimmingWhitespace() -> String {
        var slice = Substring(self)
        while slice.first?.isWhitespace == true { slice.removeFirst() }
        while slice.last?.isWhitespace == true { slice.removeLast() }
        return String(slice)
    }
}
