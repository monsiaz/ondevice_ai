import Foundation

public extension InferenceFailure {
    init(wrapping error: any Error) {
        if let failure = error as? InferenceFailure {
            self = failure
        } else {
            self = .engine(description: error.localizedDescription)
        }
    }
}
