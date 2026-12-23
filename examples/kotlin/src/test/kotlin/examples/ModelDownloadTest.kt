package examples

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertNull

class ModelDownloadTest {
    @Test
    fun `a download cut at sixty percent resumes from there`() {
        val paused = listOf(DownloadEvent.Start(1000, 5000), DownloadEvent.Received(600), DownloadEvent.ConnectionLost)
            .fold<DownloadEvent, ModelDownload>(ModelDownload.NotDownloaded) { state, event -> state.after(event) }

        assertEquals(ModelDownload.Paused(600, 1000), paused)
        assertEquals("bytes=600-", paused.rangeHeader())

        val verifying = paused.after(DownloadEvent.Resume).after(DownloadEvent.Received(400))
        assertEquals(ModelDownload.Verifying, verifying)
        assertEquals(ModelDownload.Downloaded, verifying.after(DownloadEvent.Checksum(matches = true)))
    }

    @Test
    fun `a killed process finds its download paused at the length of the partial file`() {
        assertEquals(ModelDownload.Paused(58_000_000, 229_309_376), restoredDownload(58_000_000, 229_309_376))
        assertEquals(ModelDownload.Verifying, restoredDownload(229_309_376, 229_309_376))
        assertEquals(ModelDownload.NotDownloaded, restoredDownload(null, 229_309_376))
    }

    @Test
    fun `a wrong checksum fails and can start again`() {
        val failed = ModelDownload.Verifying.after(DownloadEvent.Checksum(matches = false))
        assertEquals(ModelDownload.Failed(ModelDownload.Reason.ChecksumMismatch), failed)
        assertEquals(ModelDownload.Downloading(0, 1000), failed.after(DownloadEvent.Start(1000, 5000)))
    }

    @Test
    fun `events out of place change nothing`() {
        assertEquals(ModelDownload.Downloaded, ModelDownload.Downloaded.after(DownloadEvent.Received(10)))
        assertNull(ModelDownload.NotDownloaded.rangeHeader())
    }
}
