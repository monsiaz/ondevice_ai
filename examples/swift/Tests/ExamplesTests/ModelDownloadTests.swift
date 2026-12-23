import Testing
@testable import Examples

@Test func aDownloadCutAtSixtyPercentResumesFromThere() {
    var download = ModelDownload.notDownloaded
    for event: ModelDownload.Event in [.start(totalBytes: 1000, freeStorageBytes: 5000), .received(bytes: 600), .connectionLost] {
        download = download.after(event)
    }
    #expect(download == .paused(receivedBytes: 600, totalBytes: 1000))
    #expect(download.rangeHeader == "bytes=600-")

    download = download.after(.resume).after(.received(bytes: 400))
    #expect(download == .verifying)
    #expect(download.after(.checksum(matches: true)) == .downloaded)
}

@Test func aWrongChecksumFailsAndCanStartAgain() {
    let failed = ModelDownload.verifying.after(.checksum(matches: false))
    #expect(failed == .failed(.checksumMismatch))
    #expect(failed.after(.start(totalBytes: 1000, freeStorageBytes: 5000)) == .downloading(receivedBytes: 0, totalBytes: 1000))
}

@Test func aDownloadLargerThanFreeStorageDoesNotStart() {
    #expect(ModelDownload.notDownloaded.after(.start(totalBytes: 1000, freeStorageBytes: 999)) == .failed(.notEnoughStorage))
}

@Test func eventsOutOfPlaceChangeNothing() {
    #expect(ModelDownload.downloaded.after(.received(bytes: 10)) == .downloaded)
    #expect(ModelDownload.notDownloaded.after(.resume) == .notDownloaded)
    #expect(ModelDownload.notDownloaded.rangeHeader == nil)
}
