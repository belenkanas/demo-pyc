"""Generación (la "G" de RAG) con la API de Claude.

Si no hay ANTHROPIC_API_KEY, funciona en "modo demo": devuelve el fragmento
recuperado tal cual, así se puede probar todo sin gastar nada.
"""
import os

MODELO = os.getenv("MODELO", "claude-haiku-5-5")

SYSTEM_PROMPT = (
    "Sos el asistente de P&C. Respondé SOLO con la información de las guías "
    "que se te pasan. Si las guías no alcanzan, decí que no tenés esa información "
    "y sugerí escribir a P&C. Respondé en {idioma}, en 2 o 3 oraciones."
)


def armar_contexto(fragmentos: list[dict]) -> str:
    return "\n\n".join(f"<guia id='{f['id']}'>{f['texto']}</guia>" for f in fragmentos)


def generar(pregunta: str, fragmentos: list[dict], idioma: str = "es") -> str:
    if not fragmentos:
        return "No encontré información sobre eso en las guías. Escribí a P&C."

    if not os.getenv("ANTHROPIC_API_KEY"):
        return f"[modo demo] {fragmentos[0]['texto']}"

    import anthropic

    cliente = anthropic.Anthropic()
    respuesta = cliente.messages.create(
        model=MODELO,
        max_tokens=300,
        system=SYSTEM_PROMPT.format(idioma="español" if idioma == "es" else "inglés"),
        messages=[{
            "role": "user",
            "content": f"{armar_contexto(fragmentos)}\n\nPregunta: {pregunta}",
        }],
    )
    return respuesta.content[0].text


def generar_stream(pregunta: str, fragmentos: list[dict], idioma: str = "es"):
    """Versión en streaming: va devolviendo el texto en partes."""
    if not os.getenv("ANTHROPIC_API_KEY") or not fragmentos:
        for palabra in generar(pregunta, fragmentos, idioma).split(" "):
            yield palabra + " "
        return

    import anthropic

    cliente = anthropic.Anthropic()
    with cliente.messages.stream(
        model=MODELO,
        max_tokens=300,
        system=SYSTEM_PROMPT.format(idioma="español" if idioma == "es" else "inglés"),
        messages=[{
            "role": "user",
            "content": f"{armar_contexto(fragmentos)}\n\nPregunta: {pregunta}",
        }],
    ) as stream:
        yield from stream.text_stream
