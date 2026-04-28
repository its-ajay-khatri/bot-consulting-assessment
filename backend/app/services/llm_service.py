from langchain_ollama import ChatOllama
import os
from dotenv import load_dotenv

# Load env variables
load_dotenv()


MODEL_NAME = os.getenv("LLM_MODEL", "llama3.2:3b")
TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", 0.7))

llm = ChatOllama(
    model=MODEL_NAME,
    temperature=TEMPERATURE
)

def generate_response(messages):
    return llm.invoke(messages).content