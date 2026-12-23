package examples

sealed interface ModelDownload {
    data object NotDownloaded : ModelDownload
    data class Downloading(val receivedBytes: Long, val totalBytes: Long) : ModelDownload
    data class Paused(val receivedBytes: Long, val totalBytes: Long) : ModelDownload
    data object Verifying : ModelDownload
    data object Downloaded : ModelDownload
    data class Failed(val reason: Reason) : ModelDownload

    enum class Reason { NotEnoughStorage, ChecksumMismatch }
}

sealed interface DownloadEvent {
    data class Start(val totalBytes: Long, val freeStorageBytes: Long) : DownloadEvent
    data class Received(val bytes: Long) : DownloadEvent
    data object Pause : DownloadEvent
    data object ConnectionLost : DownloadEvent
    data object Resume : DownloadEvent
    data class Checksum(val matches: Boolean) : DownloadEvent
    data object Delete : DownloadEvent
}

/** An event that makes no sense in the current state leaves it unchanged. */
fun ModelDownload.after(event: DownloadEvent): ModelDownload = when {
    event is DownloadEvent.Delete -> ModelDownload.NotDownloaded

    event is DownloadEvent.Start && (this is ModelDownload.NotDownloaded || this is ModelDownload.Failed) ->
        if (event.totalBytes > event.freeStorageBytes) {
            ModelDownload.Failed(ModelDownload.Reason.NotEnoughStorage)
        } else {
            ModelDownload.Downloading(0, event.totalBytes)
        }

    this is ModelDownload.Downloading && event is DownloadEvent.Received -> {
        val received = minOf(receivedBytes + event.bytes, totalBytes)
        if (received == totalBytes) ModelDownload.Verifying else copy(receivedBytes = received)
    }

    this is ModelDownload.Downloading && (event is DownloadEvent.Pause || event is DownloadEvent.ConnectionLost) ->
        ModelDownload.Paused(receivedBytes, totalBytes)

    this is ModelDownload.Paused && event is DownloadEvent.Resume ->
        ModelDownload.Downloading(receivedBytes, totalBytes)

    this is ModelDownload.Verifying && event is DownloadEvent.Checksum ->
        if (event.matches) ModelDownload.Downloaded else ModelDownload.Failed(ModelDownload.Reason.ChecksumMismatch)

    else -> this
}

/**
 * The state after the process was killed: nothing was saved but the partial file,
 * so its length says where the download stopped.
 */
fun restoredDownload(partialFileBytes: Long?, totalBytes: Long): ModelDownload = when {
    partialFileBytes == null -> ModelDownload.NotDownloaded
    partialFileBytes >= totalBytes -> ModelDownload.Verifying
    else -> ModelDownload.Paused(partialFileBytes, totalBytes)
}

/** The `Range` header that asks the server for the bytes still missing. */
fun ModelDownload.rangeHeader(): String? = when {
    this is ModelDownload.Downloading && receivedBytes > 0 -> "bytes=$receivedBytes-"
    this is ModelDownload.Paused && receivedBytes > 0 -> "bytes=$receivedBytes-"
    else -> null
}
