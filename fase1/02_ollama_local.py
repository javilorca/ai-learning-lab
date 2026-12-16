import httpx
import json

def chat_ollama(model: str, prompt: str) -> str:
    response = httpx.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False},
        timeout=120
    )
    return response.json()["response"]

for model in ["llama3.2", "qwen2.5:7b"]:
    print(f"\n=== {model} ===")
    print(chat_ollama(model, "¿Qué es un embedding? En 2 frases."))