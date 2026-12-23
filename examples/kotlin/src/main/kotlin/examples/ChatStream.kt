package examples

import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Job
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch

data class ChatUiState(
    val question: String = "",
    val answer: String = "",
    val generating: Boolean = false,
    val failure: String? = null,
)

fun interface ReplyGenerator {
    fun reply(question: String): Flow<String>
}

/** Holds what a chat screen draws. A ViewModel passes its `viewModelScope`. */
class ChatStream(private val generator: ReplyGenerator, private val scope: CoroutineScope) {
    private val mutableState = MutableStateFlow(ChatUiState())
    val state: StateFlow<ChatUiState> = mutableState.asStateFlow()

    private var generation: Job? = null

    fun send(question: String) {
        if (mutableState.value.generating) return
        mutableState.value = ChatUiState(question = question, generating = true)
        generation = scope.launch {
            try {
                generator.reply(question).collect { piece ->
                    mutableState.update { it.copy(answer = it.answer + piece) }
                }
            } catch (stopped: CancellationException) {
                throw stopped
            } catch (failure: Exception) {
                mutableState.update { it.copy(failure = failure.message ?: failure.toString()) }
            } finally {
                mutableState.update { it.copy(generating = false) }
            }
        }
    }

    /** What the model wrote before the stop stays on screen. */
    fun stop() {
        generation?.cancel()
    }
}
