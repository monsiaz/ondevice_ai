import Foundation

public enum ModelDownload: Sendable, Equatable {
    case notDownloaded
    case downloading(receivedBytes: Int64, totalBytes: Int64)
    case paused(receivedBytes: Int64, totalBytes: Int64)
    case verifying
    case downloaded
    case failed(Failure)

    public enum Failure: Sendable, Equatable {
        case notEnoughStorage
        case checksumMismatch
    }

    public enum Event: Sendable, Equatable {
        case start(totalBytes: Int64, freeStorageBytes: Int64)
        case received(bytes: Int64)
        case pause
        case connectionLost
        case resume
        case checksum(matches: Bool)
        case delete
    }

    /// An event that makes no sense in the current state leaves it unchanged.
    public func after(_ event: Event) -> ModelDownload {
        switch (self, event) {
        case let (.notDownloaded, .start(total, free)), let (.failed, .start(total, free)):
            return total > free ? .failed(.notEnoughStorage) : .downloading(receivedBytes: 0, totalBytes: total)

        case let (.downloading(received, total), .received(bytes)):
            let sum = min(received + bytes, total)
            return sum == total ? .verifying : .downloading(receivedBytes: sum, totalBytes: total)

        case let (.downloading(received, total), .pause), let (.downloading(received, total), .connectionLost):
            return .paused(receivedBytes: received, totalBytes: total)

        case let (.paused(received, total), .resume):
            return .downloading(receivedBytes: received, totalBytes: total)

        case let (.verifying, .checksum(matches)):
            return matches ? .downloaded : .failed(.checksumMismatch)

        case (_, .delete):
            return .notDownloaded

        default:
            return self
        }
    }

    /// The `Range` header that asks the server for the bytes still missing.
    public var rangeHeader: String? {
        switch self {
        case let .downloading(received, _) where received > 0, let .paused(received, _) where received > 0:
            "bytes=\(received)-"
        default:
            nil
        }
    }
}
