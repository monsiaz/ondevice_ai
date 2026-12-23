package examples

import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.test.runCurrent
import kotlinx.coroutines.test.runTest
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse

class ChatStreamTest {
    @Test
    fun `pieces accumulate into one answer`() = runTest {
        val chat = ChatStream({ flowOf("Par", "is", ".") }, backgroundScope)
        chat.send("Capital of France?")
        runCurrent()

        assertEquals(ChatUiState(question = "Capital of France?", answer = "Paris."), chat.state.value)
    }

    @Test
    fun `stopping keeps what was written`() = runTest {
        val chat = ChatStream({ flow { emit("Once"); awaitCancellation() } }, backgroundScope)
        chat.send("Tell a story")
        runCurrent()
        chat.stop()
        runCurrent()

        assertEquals("Once", chat.state.value.answer)
        assertFalse(chat.state.value.generating)
    }

    @Test
    fun `a failing engine reports its message`() = runTest {
        val chat = ChatStream({ flow { error("model file missing") } }, backgroundScope)
        chat.send("Hello")
        runCurrent()

        assertEquals("model file missing", chat.state.value.failure)
        assertFalse(chat.state.value.generating)
    }
}
