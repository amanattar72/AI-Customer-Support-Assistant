import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT/".env")

class ConfigurationError(Exception):
    """Raise Exception when .env file is not there."""

def get_ollama_model() -> str:
    model_name = os.getenv("OLLAMA_MODEL", "").strip()
    if model_name == "":
        raise ConfigurationError("Model not found.")
    return model_name

def get_ollama_base_url() -> str:
    base_url = os.getenv("OLLAMA_BASE_URL", "").strip()
    if base_url == "":
        raise ConfigurationError("Base URL not found.")
    return base_url