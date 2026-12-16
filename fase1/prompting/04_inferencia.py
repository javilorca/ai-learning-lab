import os
from dotenv import load_dotenv
import anthropic

load_dotenv(os.path.expanduser("~/.env"))
client = anthropic.Anthropic()

def prompt(system: str, user: str, max_tokens: int = 500) -> str:
    msg = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}]
    )
    for block in msg.content:
        if block.type == "text":
            return block.text
    return ""

# Inferencia 1: Detectar sentimiento de un ticket
ticket = "Llevamos una semana sin poder facturar. Es un desastre total, nadie nos da solución."

sentimiento = prompt(
    system="Eres analista de soporte Odoo. Clasifica el sentimiento del cliente.",
    user=f"""Clasifica el sentimiento del siguiente ticket en una sola palabra:
positivo | neutro | frustrado | urgente | crítico

Ticket: {ticket}

Responde solo con la palabra."""
)
print(f"Sentimiento detectado: {sentimiento.strip()}")

# Inferencia 2: Inferir módulo afectado sin que el cliente lo diga
descripcion = "No puedo generar el archivo XML para presentar el IVA este mes."

modulo = prompt(
    system="Eres consultor Odoo con experiencia en todos los módulos.",
    user=f"""El cliente describe su problema. Infiere qué módulo de Odoo está afectado.
Responde con: nombre_modulo | motivo (una frase corta)

Problema: {descripcion}"""
)
print(f"\nMódulo inferido: {modulo.strip()}")

# Inferencia 3: Prioridad automática combinando señales
contexto = {
    "sentimiento": sentimiento.strip(),
    "descripcion": descripcion,
    "dias_sin_resolver": 3
}

prioridad = prompt(
    system="Eres el sistema de triage de soporte de Odoo.",
    user=f"""Dado este contexto, asigna una prioridad: P1 (crítico) | P2 (alto) | P3 (medio) | P4 (bajo)

Sentimiento del cliente: {contexto['sentimiento']}
Problema: {contexto['descripcion']}
Días sin resolver: {contexto['dias_sin_resolver']}

Responde con: PRIORIDAD | motivo (una frase)"""
)
print(f"\nPrioridad asignada: {prioridad.strip()}")