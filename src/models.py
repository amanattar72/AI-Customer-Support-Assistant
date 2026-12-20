from langchain_ollama import ChatOllama
from src.config import get_ollama_model, get_ollama_base_url

def create_chat_model() -> ChatOllama:
    return ChatOllama(
        model=get_ollama_model(),
        base_url=get_ollama_base_url(),
        temperature=0.2,
    )