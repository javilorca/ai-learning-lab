import os, json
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

# Email real de cliente (anonimizado)
email_cliente = """
Hola equipo,
Llevamos tres días con un problema en las órdenes de compra. Cuando confirmamos
una orden, el sistema descuenta el stock de forma automática aunque el material
no ha llegado al almacén. Esto nos está generando diferencias en el inventario
y el encargado de almacén está bloqueado para hacer sus tareas.
La urgencia es alta porque tenemos una entrega importante el viernes.
Gracias,
Ana (Responsable de Compras)
"""

# Uso 1: Resumen ejecutivo
resumen = prompt(
    system="Eres agente de soporte de Odoo. Responde siempre en español.",
    user=f"Resume en máximo 2 frases el problema del cliente:\n\n{email_cliente}"
)
print("=== Resumen ejecutivo ===")
print(resumen)

# Uso 2: Extracción de datos estructurados (JSON)
extraccion = prompt(
    system="Eres agente de soporte de Odoo. Extrae datos y devuelve SOLO JSON válido, sin texto extra.",
    user=f"""Del siguiente email extrae:
- modulo_afectado (string)
- urgencia ("alta"|"media"|"baja")
- impacto_negocio (string, max 10 palabras)
- fecha_limite (string o null)
- contacto (nombre y rol)

Email:
{email_cliente}

Responde únicamente con el JSON."""
)
print("\n=== Datos estructurados (JSON) ===")
print(extraccion)

# Limpia el bloque markdown si el modelo lo añadió
extraccion = extraccion.strip()
if extraccion.startswith("```"):
    extraccion = extraccion.split("```")[1]
    if extraccion.startswith("json"):
        extraccion = extraccion[4:]
extraccion = extraccion.strip()

# Verifica que es JSON válido
try:
    datos = json.loads(extraccion)
    print(f"\n✓ JSON válido - urgencia: {datos.get('urgencia')}")
except json.JSONDecodeError:
    print("\n✗ El modelo no devolvió JSON limpio — ajustar prompt")