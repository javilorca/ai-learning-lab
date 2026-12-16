import os
from dotenv import load_dotenv
import anthropic

load_dotenv(os.path.expanduser("~/.env"))
client = anthropic.Anthropic()

def prompt(system: str, user: str) -> str:
    msg = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=600,
        system=system,
        messages=[{"role": "user", "content": user}]
    )
    for block in msg.content:
        if block.type == "text":
            return block.text
    return ""

descripcion_producto = """
Producto: Módulo de Gestión de Proyectos Odoo
Integración nativa con contabilidad y RRHH. Control de tareas, hitos y presupuesto.
Generación automática de facturas por horas trabajadas.
Paneles de control con KPIs en tiempo real. Compatible Odoo 16 y 17.
"""

# Intento 1: prompt vago
v1 = prompt(
    system="Eres redactor de contenido técnico.",
    user=f"Escribe una descripción del producto:\n{descripcion_producto}"
)
print("=== V1: prompt vago ===")
print(v1)
print(f"\nLongitud: {len(v1.split())} palabras\n")

# Intento 2: añadir restricciones de formato
v2 = prompt(
    system="Eres redactor de contenido técnico para una empresa partner de Odoo.",
    user=f"""Escribe una descripción comercial del siguiente módulo de Odoo.
Formato: máximo 3 frases, orientado a directores de operaciones, enfatiza el ahorro de tiempo.

Módulo:
{descripcion_producto}"""
)
print("=== V2: con restricciones ===")
print(v2)
print(f"\nLongitud: {len(v2.split())} palabras\n")

# Intento 3: añadir ejemplo del tono deseado
v3 = prompt(
    system="Eres redactor de contenido técnico para una empresa partner de Odoo.",
    user=f"""Escribe una descripción comercial del siguiente módulo de Odoo.
Formato: máximo 3 frases, orientado a directores de operaciones, enfatiza el ahorro de tiempo.
Tono deseado: "Elimina el 90% del trabajo manual en facturación de proyectos."

Módulo:
{descripcion_producto}"""
)
print("=== V3: con ejemplo de tono ===")
print(v3)
print(f"\nLongitud: {len(v3.split())} palabras\n")