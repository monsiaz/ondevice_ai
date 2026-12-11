import Foundation

public enum DownloadPause: Sendable, Equatable {
    case noNetwork
    case lowDataMode
}

public struct TransferProgress: Sendable, Equatable {
    public let fraction: Double
    /// Set while the transfer cannot move and will continue by itself.
    public let pause: DownloadPause?

    public init(fraction: Double, pause: DownloadPause? = nil) {
        self.fraction = fraction
        self.pause = pause
    }
}

public struct InsufficientSpaceError: Error, Sendable, Equatable {
    public let requiredBytes: Int64

    public init(requiredBytes: Int64) {
        self.requiredBytes = requiredBytes
    }
}
