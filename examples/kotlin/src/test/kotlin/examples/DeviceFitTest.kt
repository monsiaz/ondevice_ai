package examples

import kotlin.test.Test
import kotlin.test.assertEquals

class DeviceFitTest {
    private val gigabyte = 1L shl 30

    @Test
    fun `weights above three quarters of the memory are refused`() {
        assertEquals(DeviceFit.TooLarge, deviceFit(weightsBytes = 2_500_000_000, deviceMemoryBytes = 3 * gigabyte))
    }

    @Test
    fun `weights above half of the memory get a warning`() {
        assertEquals(DeviceFit.Tight, deviceFit(weightsBytes = 2_000_000_000, deviceMemoryBytes = 3 * gigabyte))
    }

    @Test
    fun `a small model fits`() {
        assertEquals(DeviceFit.Fits, deviceFit(weightsBytes = 230_000_000, deviceMemoryBytes = 3 * gigabyte))
    }
}
