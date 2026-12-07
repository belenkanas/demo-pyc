"""API del chatbot de P&C con FastAPI.

Muestra: path param, query param, body (Pydantic), errores, dependencias y SSE.
Correr con:  uvicorn app:app --reload   y abrir http://127.0.0.1:8000/docs
"""
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from llm import generar, generar_stream
from rag import Buscador

app = FastAPI(title="Chatbot P&C (demo)")

CANALES = {"teams", "web"}
_buscador = Buscador()


class Pregunta(BaseModel):
    texto: str = Field(min_length=3, examples=["¿Cómo pido vacaciones?"])


class Respuesta(BaseModel):
    respuesta: str
    fuentes: list[str]


# Dependencia: FastAPI la inyecta en cada endpoint que la pida.
def get_buscador() -> Buscador:
    return _buscador


def validar_canal(canal: str) -> str:
    if canal not in CANALES:
        raise HTTPException(status_code=404, detail=f"Canal '{canal}' no existe")
    return canal


@app.post("/chat/{canal}", response_model=Respuesta)
async def chat(
    canal: str,                      # sale de la ruta
    pregunta: Pregunta,              # sale del cuerpo JSON
    idioma: str = "es",              # sale de la query: ?idioma=en
    buscador: Buscador = Depends(get_buscador),
):
    validar_canal(canal)
    fragmentos = buscador.buscar(pregunta.texto)
    texto = generar(pregunta.texto, fragmentos, idioma)
    return Respuesta(respuesta=texto, fuentes=[f["id"] for f in fragmentos])


@app.post("/chat/{canal}/stream")
async def chat_stream(
    canal: str,
    pregunta: Pregunta,
    idioma: str = "es",
    buscador: Buscador = Depends(get_buscador),
):
    validar_canal(canal)
    fragmentos = buscador.buscar(pregunta.texto)

    def eventos():
        for parte in generar_stream(pregunta.texto, fragmentos, idioma):
            yield f"data: {parte}\n\n"
        yield "data: [FIN]\n\n"

    return StreamingResponse(eventos(), media_type="text/event-stream")
