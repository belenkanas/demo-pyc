"""Tests con TestClient: funciones def normales y client.post sin await,
aunque los endpoints sean async (pregunta 8 del cuestionario)."""
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_chat_responde_con_fuentes():
    r = client.post("/chat/teams", json={"texto": "¿Cómo pido vacaciones en Workday?"})
    assert r.status_code == 200
    assert "request-time-off" in r.json()["fuentes"]


def test_canal_inexistente_da_404():
    r = client.post("/chat/whatsapp", json={"texto": "hola, consulta"})
    assert r.status_code == 404


def test_body_invalido_da_422():
    r = client.post("/chat/web", json={"texto": "a"})
    assert r.status_code == 422


def test_idioma_por_query():
    r = client.post("/chat/web?idioma=en", json={"texto": "¿Cuándo cobro el sueldo?"})
    assert r.status_code == 200


def test_stream_termina_con_fin():
    r = client.post("/chat/web/stream", json={"texto": "¿Cuántos días de vacaciones tengo?"})
    assert r.status_code == 200
    assert "data: [FIN]" in r.text
