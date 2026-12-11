import Foundation
import Observation

@MainActor @Observable
public final class ModelLibrary {
    private struct ActiveDownload {
        let token: UUID
        let task: Task<URL, any Error>
    }

    @ObservationIgnored private let downloader: any ModelDownloading
    @ObservationIgnored private var activeDownloads: [String: ActiveDownload] = [:]
    private var states: [String: ModelDownloadState] = [:]

    public init(downloader: any ModelDownloading) {
        self.downloader = downloader
    }

    public func state(of modelID: String) -> ModelDownloadState {
        states[modelID] ?? .notDownloaded
    }

    public func download(_ modelID: String, requiredBytes: Int64 = 0) async {
        switch state(of: modelID) {
        case .downloading, .paused, .downloaded:
            return
        case .notDownloaded, .failed, .insufficientSpace:
            break
        }
        if let available = downloader.availableBytes(), available < requiredBytes {
            states[modelID] = .insufficientSpace(requiredBytes: requiredBytes)
            return
        }
        await run(modelID)
    }

    private func run(_ modelID: String) async {
        let token = UUID()
        let downloader = downloader
        let (updates, reporter) = AsyncStream.makeStream(
            of: TransferProgress.self,
            bufferingPolicy: .bufferingNewest(1)
        )
        let task = Task {
            defer { reporter.finish() }
            return try await downloader.download(modelID: modelID) { reporter.yield($0) }
        }
        Task {
            for await progress in updates { publish(progress, for: modelID, token: token) }
        }
        activeDownloads[modelID] = ActiveDownload(token: token, task: task)
        states[modelID] = .downloading(fraction: 0)

        do {
            _ = try await task.value
            finish(modelID, token: token, as: .downloaded)
        } catch let error as InsufficientSpaceError {
            finish(modelID, token: token, as: .insufficientSpace(requiredBytes: error.requiredBytes))
        } catch {
            finish(modelID, token: token, as: .failed(description: error.localizedDescription))
        }
    }

    public func cancelDownload(_ modelID: String) {
        guard let active = activeDownloads.removeValue(forKey: modelID) else { return }
        active.task.cancel()
        states[modelID] = .notDownloaded
        Task { await discardPartialFiles(of: modelID, after: active.task) }
    }

    public func delete(_ modelID: String) {
        cancelDownload(modelID)
        do {
            try downloader.remove(modelID: modelID)
            states[modelID] = .notDownloaded
        } catch {
            states[modelID] = .failed(description: error.localizedDescription)
        }
    }

    /// Re-reads the disk and picks up transfers an earlier launch left unfinished.
    public func refresh(modelIDs: [String]) {
        reloadStates(modelIDs: modelIDs)
        resumeInterruptedDownloads(modelIDs: modelIDs)
    }

    /// Re-reads the disk without starting anything: a model whose transfer was left unfinished shows as not downloaded.
    public func reloadStates(modelIDs: [String]) {
        for modelID in modelIDs where activeDownloads[modelID] == nil {
            states[modelID] = downloader.localDirectory(for: modelID) == nil ? .notDownloaded : .downloaded
        }
    }

    /// Continues the transfers an earlier launch left unfinished, for models that are not complete.
    public func resumeInterruptedDownloads(modelIDs: [String]) {
        let interrupted = Set(downloader.interruptedDownloads())
        for modelID in modelIDs where interrupted.contains(modelID) && activeDownloads[modelID] == nil {
            switch state(of: modelID) {
            case .downloading, .paused, .downloaded: continue
            case .notDownloaded, .failed, .insufficientSpace: break
            }
            states[modelID] = .downloading(fraction: 0)
            Task { await run(modelID) }
        }
    }

    private func discardPartialFiles(of modelID: String, after task: Task<URL, any Error>) async {
        _ = await task.result
        guard activeDownloads[modelID] == nil else { return }
        do {
            try downloader.remove(modelID: modelID)
        } catch {
            states[modelID] = .failed(description: error.localizedDescription)
        }
    }

    private func publish(_ progress: TransferProgress, for modelID: String, token: UUID) {
        guard activeDownloads[modelID]?.token == token else { return }
        let reached: Double = switch state(of: modelID) {
        case let .downloading(fraction), let .paused(fraction, _): fraction
        default: 0
        }
        let fraction = max(reached, min(max(progress.fraction, 0), 1))
        states[modelID] = if let reason = progress.pause {
            .paused(fraction: fraction, reason: reason)
        } else {
            .downloading(fraction: fraction)
        }
    }

    private func finish(_ modelID: String, token: UUID, as outcome: ModelDownloadState) {
        guard activeDownloads[modelID]?.token == token else { return }
        activeDownloads[modelID] = nil
        states[modelID] = outcome
    }
}
