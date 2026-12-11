import Foundation

public protocol ModelDownloading: Sendable {
    /// Downloads the model, or continues a transfer that was started earlier and is still unfinished.
    func download(modelID: String, progress: @escaping @Sendable (TransferProgress) -> Void) async throws -> URL
    /// Models whose transfer was started in an earlier launch and is not finished.
    func interruptedDownloads() -> [String]
    func localDirectory(for modelID: String) -> URL?
    func remove(modelID: String) throws
    func availableBytes() -> Int64?
}
