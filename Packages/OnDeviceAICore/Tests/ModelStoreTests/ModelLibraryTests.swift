import Foundation
import ModelStore
import Testing

@MainActor
struct ModelLibraryTests {
    private let modelID = "mlx-community/Qwen3-4B-4bit"

    private func waitUntil(_ library: ModelLibrary, is expected: ModelDownloadState) async -> Bool {
        for _ in 0 ..< 400 {
            if library.state(of: modelID) == expected { return true }
            try? await Task.sleep(for: .milliseconds(5))
        }
        return false
    }

    @Test func `a model nobody asked about is not downloaded`() {
        let library = ModelLibrary(downloader: FakeDownloader())
        #expect(library.state(of: modelID) == .notDownloaded)
    }

    @Test func `download progress is published while the download runs`() async {
        let gate = Gate()
        let library = ModelLibrary(downloader: FakeDownloader { progress in
            progress(TransferProgress(fraction: 0.4))
            await gate.wait()
        })
        let download = Task { await library.download(modelID) }

        #expect(await waitUntil(library, is: .downloading(fraction: 0.4)))
        await gate.open()
        await download.value
    }

    @Test func `a finished download is marked downloaded`() async {
        let library = ModelLibrary(downloader: FakeDownloader())
        await library.download(modelID)
        #expect(library.state(of: modelID) == .downloaded)
    }

    @Test func `a thrown error becomes a failed state carrying its description`() async {
        let library = ModelLibrary(downloader: FakeDownloader { _ in throw FakeDownloadFailure() })
        await library.download(modelID)
        #expect(library.state(of: modelID) == .failed(description: "disk full"))
    }

    @Test func `a failed download can be retried`() async {
        let attempts = AttemptCounter()
        let library = ModelLibrary(downloader: FakeDownloader { _ in
            if attempts.next() == 1 { throw FakeDownloadFailure() }
        })
        await library.download(modelID)
        await library.download(modelID)
        #expect(library.state(of: modelID) == .downloaded)
    }

    @Test func `cancelling returns to not downloaded and a late result does not override it`() async {
        let library = ModelLibrary(downloader: FakeDownloader { _ in
            try await Task.sleep(for: .seconds(60))
        })
        let download = Task { await library.download(modelID) }
        #expect(await waitUntil(library, is: .downloading(fraction: 0)))

        library.cancelDownload(modelID)
        await download.value

        #expect(library.state(of: modelID) == .notDownloaded)
    }

    @Test func `cancelling a download removes its partial files`() async {
        let downloader = FakeDownloader { _ in try await Task.sleep(for: .seconds(60)) }
        let library = ModelLibrary(downloader: downloader)
        let download = Task { await library.download(modelID) }
        #expect(await waitUntil(library, is: .downloading(fraction: 0)))

        library.cancelDownload(modelID)
        await download.value

        for _ in 0 ..< 400 where downloader.removedModelIDs.isEmpty {
            try? await Task.sleep(for: .milliseconds(5))
        }
        #expect(downloader.removedModelIDs == [modelID])
        #expect(library.state(of: modelID) == .notDownloaded)
    }

    @Test func `a failed cleanup after cancelling surfaces the real error`() async {
        let library = ModelLibrary(downloader: FakeDownloader(removalFailure: FakeDownloadFailure()) { _ in
            try await Task.sleep(for: .seconds(60))
        })
        let download = Task { await library.download(modelID) }
        #expect(await waitUntil(library, is: .downloading(fraction: 0)))

        library.cancelDownload(modelID)
        await download.value

        #expect(await waitUntil(library, is: .failed(description: "disk full")))
    }

    @Test func `a download needing more space than is free does not start`() async {
        let downloader = FakeDownloader(freeBytes: 1000)
        let library = ModelLibrary(downloader: downloader)

        await library.download(modelID, requiredBytes: 2000)

        #expect(library.state(of: modelID) == .insufficientSpace(requiredBytes: 2000))
        #expect(downloader.downloadCount == 0)
    }

    @Test func `a download that fits in the free space runs`() async {
        let library = ModelLibrary(downloader: FakeDownloader(freeBytes: 2000))
        await library.download(modelID, requiredBytes: 2000)
        #expect(library.state(of: modelID) == .downloaded)
    }

    @Test func `an unknown amount of free space does not block the download`() async {
        let library = ModelLibrary(downloader: FakeDownloader(freeBytes: nil))
        await library.download(modelID, requiredBytes: 1 << 40)
        #expect(library.state(of: modelID) == .downloaded)
    }

    @Test func `a download refused for space can be retried once space is freed`() async {
        let downloader = FakeDownloader(freeBytes: 1000)
        let library = ModelLibrary(downloader: downloader)
        await library.download(modelID, requiredBytes: 2000)
        await library.download(modelID, requiredBytes: 500)
        #expect(library.state(of: modelID) == .downloaded)
    }

    @Test func `a second download of the same model while one runs is ignored`() async {
        let gate = Gate()
        let downloader = FakeDownloader { _ in await gate.wait() }
        let library = ModelLibrary(downloader: downloader)
        let first = Task { await library.download(modelID) }
        #expect(await waitUntil(library, is: .downloading(fraction: 0)))

        await library.download(modelID)
        await gate.open()
        await first.value

        #expect(downloader.downloadCount == 1)
    }

    @Test func `downloading a model already on disk does nothing`() async {
        let downloader = FakeDownloader()
        downloader.install(modelID)
        let library = ModelLibrary(downloader: downloader)
        library.refresh(modelIDs: [modelID])

        await library.download(modelID)

        #expect(downloader.downloadCount == 0)
    }

    @Test func `deleting a downloaded model removes it from disk`() async {
        let downloader = FakeDownloader()
        let library = ModelLibrary(downloader: downloader)
        await library.download(modelID)

        library.delete(modelID)

        #expect(library.state(of: modelID) == .notDownloaded)
        #expect(downloader.localDirectory(for: modelID) == nil)
    }

    @Test func `a deletion failure surfaces as a failed state`() {
        let library = ModelLibrary(downloader: FakeDownloader(removalFailure: FakeDownloadFailure()))
        library.delete(modelID)
        #expect(library.state(of: modelID) == .failed(description: "disk full"))
    }

    @Test func `refresh re-reads the disk`() {
        let downloader = FakeDownloader()
        let library = ModelLibrary(downloader: downloader)
        downloader.install(modelID)

        library.refresh(modelIDs: [modelID])

        #expect(library.state(of: modelID) == .downloaded)
    }

    @Test func `a pause reported by the downloader is shown with the progress already made`() async {
        let gate = Gate()
        let library = ModelLibrary(downloader: FakeDownloader { progress in
            progress(TransferProgress(fraction: 0.3))
            progress(TransferProgress(fraction: 0.3, pause: .lowDataMode))
            await gate.wait()
        })
        let download = Task { await library.download(modelID) }

        #expect(await waitUntil(library, is: .paused(fraction: 0.3, reason: .lowDataMode)))
        await gate.open()
        await download.value
    }

    @Test func `a burst of progress reports ends on the latest one`() async {
        let gate = Gate()
        let library = ModelLibrary(downloader: FakeDownloader { progress in
            for step in 1 ... 2000 { progress(TransferProgress(fraction: Double(step) / 2000)) }
            await gate.wait()
        })
        let download = Task { await library.download(modelID) }

        #expect(await waitUntil(library, is: .downloading(fraction: 1)))
        await gate.open()
        await download.value
    }

    @Test func `progress resumes after a pause ends`() async {
        let gate = Gate()
        let library = ModelLibrary(downloader: FakeDownloader { progress in
            progress(TransferProgress(fraction: 0.3, pause: .noNetwork))
            progress(TransferProgress(fraction: 0.35))
            await gate.wait()
        })
        let download = Task { await library.download(modelID) }

        #expect(await waitUntil(library, is: .downloading(fraction: 0.35)))
        await gate.open()
        await download.value
    }

    @Test func `a transfer left unfinished by an earlier launch continues when the library refreshes`() async {
        let downloader = FakeDownloader()
        downloader.interrupt(modelID)
        let library = ModelLibrary(downloader: downloader)

        library.refresh(modelIDs: [modelID])

        #expect(library.state(of: modelID) == .downloading(fraction: 0))
        #expect(await waitUntil(library, is: .downloaded))
        #expect(downloader.downloadCount == 1)
    }

    @Test func `reloading the states reads the disk without restarting an unfinished transfer`() async {
        let downloader = FakeDownloader()
        downloader.interrupt(modelID)
        let library = ModelLibrary(downloader: downloader)

        library.reloadStates(modelIDs: [modelID])
        await Task.yield()

        #expect(library.state(of: modelID) == .notDownloaded)
        #expect(downloader.downloadCount == 0)
    }

    @Test func `resuming twice starts the transfer once`() async {
        let downloader = FakeDownloader()
        downloader.interrupt(modelID)
        let library = ModelLibrary(downloader: downloader)

        library.refresh(modelIDs: [modelID])
        library.resumeInterruptedDownloads(modelIDs: [modelID])

        #expect(await waitUntil(library, is: .downloaded))
        #expect(downloader.downloadCount == 1)
    }

    @Test func `a model already complete is not resumed even if a stale transfer record exists`() {
        let downloader = FakeDownloader()
        downloader.install(modelID)
        downloader.interrupt(modelID)
        let library = ModelLibrary(downloader: downloader)

        library.refresh(modelIDs: [modelID])

        #expect(library.state(of: modelID) == .downloaded)
        #expect(downloader.downloadCount == 0)
    }

    @Test func `running out of space during the transfer shows the space needed`() async {
        let library = ModelLibrary(downloader: FakeDownloader { _ in
            throw InsufficientSpaceError(requiredBytes: 900)
        })
        await library.download(modelID)
        #expect(library.state(of: modelID) == .insufficientSpace(requiredBytes: 900))
    }

    @Test func `a model that is paused can be cancelled`() async {
        let library = ModelLibrary(downloader: FakeDownloader { progress in
            progress(TransferProgress(fraction: 0.2, pause: .noNetwork))
            try await Task.sleep(for: .seconds(60))
        })
        let download = Task { await library.download(modelID) }
        #expect(await waitUntil(library, is: .paused(fraction: 0.2, reason: .noNetwork)))

        library.cancelDownload(modelID)
        await download.value

        #expect(library.state(of: modelID) == .notDownloaded)
    }
}
