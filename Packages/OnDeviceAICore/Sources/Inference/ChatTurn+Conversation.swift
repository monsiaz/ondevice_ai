public extension [ChatTurn] {
    /// The user turn the engine has to answer; the conversation must end with it.
    func pendingQuestion() throws(InferenceFailure) -> ChatTurn {
        guard let question = last, question.role == .user else {
            throw .engine(description: "The conversation must end with a user turn.")
        }
        return question
    }

    func hasSameMessages(as other: [ChatTurn]) -> Bool {
        elementsEqual(other) { $0.role == $1.role && $0.text == $1.text }
    }
}
