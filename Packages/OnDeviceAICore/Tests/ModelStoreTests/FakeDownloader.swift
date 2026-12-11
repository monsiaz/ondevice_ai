import Foundation
import ModelStore
import Synchronization

struct FakeDownloadFailure: LocalizedError {
    var errorDescription: String? { "disk full" }
}

final class FakeDownloader: ModelDownloading {
    typealias Script = @Sendable (@escaping @Sendable (TransferProgress) -> Void) async throws -> Void

    private struct Storage {
        var directories: [String: URL] = [:]
        var downloadCount = 0
        var removedModelIDs: [String] = []
        var interrupted: [String] = []
    }

    private let storage = Mutex(Storage())
    private let script: Script
    private let removalFailure: (any Error)?
    private let freeBytes: Int64?

    init(freeBytes: Int64? = nil, removalFailure: (any Error)? = nil, script: @escaping Script = { _ in }) {
        self.freeBytes = freeBytes
        self.removalFailure = removalFailure
        self.script = script
    }

    var downloadCount: Int { storage.withLock { $0.downloadCount } }
    var removedModelIDs: [String] { storage.withLock { $0.removedModelIDs } }

    func interrupt(_ modelID: String) {
        storage.withLock { $0.interrupted.append(modelID) }
    }

    func interruptedDownloads() -> [String] {
        storage.withLock { $0.interrupted }
    }

    func install(_ modelID: String) {
        storage.withLock { $0.directories[modelID] = URL(filePath: "/models/\(modelID)") }
    }

    func download(modelID: String, progress: @escaping @Sendable (TransferProgress) -> Void) async throws -> URL {
        storage.withLock { $0.downloadCount += 1 }
        try await script(progress)
        install(modelID)
        return URL(filePath: "/models/\(modelID)")
    }

    func localDirectory(for modelID: String) -> URL? {
        storage.withLock { $0.directories[modelID] }
    }

    func remove(modelID: String) throws {
        if let removalFailure { throw removalFailure }
        storage.withLock {
            $0.directories.removeValue(forKey: modelID)
            $0.removedModelIDs.append(modelID)
        }
    }

    func availableBytes() -> Int64? { freeBytes }
}

actor Gate {
    private var isOpen = false
    private var waiters: [CheckedContinuation<Void, Never>] = []

    func wait() async {
        if isOpen { return }
        await withCheckedContinuation { waiters.append($0) }
    }

    func open() {
        isOpen = true
        waiters.forEach { $0.resume() }
        waiters = []
    }
}

final class AttemptCounter: Sendable {
    private let count = Mutex(0)

    func next() -> Int {
        count.withLock {
            $0 += 1
            return $0
        }
    }
}
