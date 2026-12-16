import os
from dotenv import load_dotenv
import anthropic

load_dotenv(os.path.expanduser("~/.env"))
client = anthropic.Anthropic()

def prompt(system: str, user: str) -> str:
    msg = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=500,
        system=system,
        messages=[{"role": "user", "content": user}]
    )
    # Busca el primer bloque de texto (ignora ThinkingBlock)
    for block in msg.content:
        if block.type == "text":
            return block.text
    return ""

# Principio 1: instrucciones claras y específicas
respuesta = prompt(
    system="Eres un consultor de Odoo experto. Responde de forma directa y concisa.",
    user="¿Cuándo conviene usar el módulo account.analytic en vez de crear un módulo propio?"
)
print("=== Instrucción clara ===")
print(respuesta)

# Principio 2: dar tiempo al modelo para "pensar" (delimitadores)
ticket = """
El cliente dice que la factura no se ha impreso bien.
El PDF sale en blanco pero en pantalla se ve correcto.
Versión Odoo 17. Lleva así 2 días.
"""
respuesta2 = prompt(
    system="Eres agente de soporte de Odoo.",
    user=f"Clasifica este ticket. Ticket: ```{ticket}``` Responde: categoría, urgencia (1-3), acción inmediata."
)
print("\n=== Clasificación de ticket ===")
print(respuesta2)