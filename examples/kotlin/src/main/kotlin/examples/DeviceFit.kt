package examples

enum class DeviceFit { Fits, Tight, TooLarge }

/**
 * The engine maps the weights file into memory, so its size is compared with the memory of the device.
 * Above [refusedAbove] of that memory the system kills the app while the model loads: the download is refused.
 */
fun deviceFit(
    weightsBytes: Long,
    deviceMemoryBytes: Long,
    refusedAbove: Double = 0.75,
    warnedAbove: Double = 0.5,
): DeviceFit {
    val share = weightsBytes.toDouble() / deviceMemoryBytes
    return when {
        share > refusedAbove -> DeviceFit.TooLarge
        share > warnedAbove -> DeviceFit.Tight
        else -> DeviceFit.Fits
    }
}
