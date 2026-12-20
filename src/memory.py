import warnings
warnings.filterwarnings(
    "ignore",
    message=r".*InMemoryChatMessageHistory.*was deprecated.*",
)
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage

_session_histories: dict[str, InMemoryChatMessageHistory] = {}

def get_session_history(session_id: str) -> InMemoryChatMessageHistory:
    if session_id not in _session_histories:
        _session_histories[session_id] = InMemoryChatMessageHistory()
    return _session_histories[session_id]

def get_messages(session_id: str) -> list[BaseMessage]:
    return list(get_session_history(session_id).messages)

def add_user_message(session_id: str, message: str) -> None:
    human_message = HumanMessage(content=message)
    get_session_history(session_id).add_message(human_message)

def add_ai_message(session_id: str, message: str) -> None:
    ai_message = AIMessage(content=message)
    get_session_history(session_id).add_message(ai_message)

def clear_history(session_id: str) -> None:
    if session_id in _session_histories:
        _session_histories[session_id].clear()