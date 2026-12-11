public enum ModelDownloadState: Sendable, Equatable {
    case notDownloaded
    case downloading(fraction: Double)
    case paused(fraction: Double, reason: DownloadPause)
    case downloaded
    case failed(description: String)
    case insufficientSpace(requiredBytes: Int64)
}
