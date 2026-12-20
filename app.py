import uuid
import streamlit as st
from src.chat import get_chat_response
from src.config import ConfigurationError, get_ollama_base_url, get_ollama_model
from src.memory import clear_history

def ensure_session() -> str:
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())
    if "messages" not in st.session_state:
        st.session_state.messages = []
    return st.session_state.session_id

def render_message(message: dict) -> None:
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message["role"] == "assistant":
            if message["requires_human_support"]:
                human_support = "Yes"
            else:
                human_support ="No"
            st.caption(
                f"Intent: {message['intent']} |"
                f"Confidence: {message['confidence']:.2f} | "
                f"Human support recommended: {human_support}"
            )
st.set_page_config(page_title="AI Customer Support Assistant")
st.title("AI Customer Support Assistant")
st.write("Ask a customer support question and the assistant will answer using this conversation. "
         "Each reply includes the detected category, a confidence score 0 to 1, "
         "and whether human support is recommeded.")
try:
    get_ollama_base_url()
    model_name = get_ollama_model()
except ConfigurationError as error:
    st.error(str(error))
    st.stop()
session_id = ensure_session()
with st.sidebar:
    st.header("About this app")
    st.write("This learning project connects a LangChain model, prompt, message history,"
             "and output parser. It answers question in this session and labels each one.")
    st.write("It does not look up customer accounts or process refunds.")
    st.write(f"Model: {model_name}")
    st.header("Supported categories")
    st.write("Billing — invoices, charges, and payments.")
    st.write("Refund — requests to get money back.")
    st.write("Technical Support — something is not working.")
    st.write("General Inquiry — hours, contact options, and other general questions.")
    st.write("Other — questions that do not fit the categories above.")
    if st.button("Clear Chat"):
        clear_history(session_id)
        st.session_state.messages = []
        st.rerun()

user_text = st.chat_input("Type your question")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.spinner("Writing a reply..."):
        result = get_chat_response(session_id, user_text)
    st.session_state.messages.append({
        "role" : "assistant",
        "content" : result.response,
        "intent" : result.intent,
        "confidence" : result.confidence,
        "requires_human_support" : result.requires_human_support,
    })
if not st.session_state.messages:
    st.info("Type a question to the box at the bottom to start the conversation.")
for message in st.session_state.messages:
    render_message(message)