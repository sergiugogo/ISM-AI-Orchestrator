import os
from ollama import Client
from dotenv import load_dotenv

load_dotenv()

OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")
OLLAMA_MODEL = os.getenv("MODEL_NAME", "gpt-oss:20b")

client = Client(
    host="https://ollama.com",
    headers={"Authorization": f"Bearer " + OLLAMA_API_KEY}
)

def stream_llm(prompt: str):
    """
    Streams LLM responses in real time (token by token).
    """
    try:
        for chunk in client.chat(
            model=OLLAMA_MODEL,
            messages=[{"role": "user", "content": prompt}],
            stream=True
        ):
            yield chunk["message"]["content"]
    except Exception as e:
        yield f"[ERROR connecting to Ollama Cloud: {e}]"

def query_llm(prompt: str) -> str:
    """
    Returns the complete LLM response at once.
    """
    try:
        response = client.chat(
            model=OLLAMA_MODEL,
            messages=[{"role": "user", "content": prompt}],
            stream=False
        )
        return response["message"]["content"]
    except Exception as e:
        return f"[ERROR connecting to Ollama Cloud: {e}]"
