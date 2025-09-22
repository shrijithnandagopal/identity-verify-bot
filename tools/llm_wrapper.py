from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os
from tools.log_helper import logger  

load_dotenv()

def get_llm():
    try:
        model = "llama3"
        llm = ChatOllama(model=model)
        logger.set_model(model)
        print(f"✅ Using primary model: {model}")
        return llm
    except Exception as e:
        fallback_model = "mistral"
        print(f"⚠️ Error loading {model}: {e}")
        print(f"🔁 Switching to backup model: {fallback_model}")
        logger.set_model(fallback_model)
        return ChatOllama(model=fallback_model)
