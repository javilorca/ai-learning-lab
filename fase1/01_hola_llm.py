import os
from dotenv import load_dotenv
import anthropic

load_dotenv(os.path.expanduser("~/.env"))

client = anthropic.Anthropic()

print("--- Streaming con Claude ---\n")

with client.messages.stream(
    model="claude-haiku-5-5",
    max_tokens=200,
    system="Eres un asistente técnico conciso. Responde siempre en español.",
    messages=[{"role": "user", "content": "¿Qué es un token en el contexto de los LLMs? Explícalo en 3 frases."}]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)

print("\n\n--- Uso de tokens ---")
message = stream.get_final_message()
print(f"Input:  {message.usage.input_tokens} tokens")
print(f"Output: {message.usage.output_tokens} tokens")