# Demo chatbot P&C

Prueba de concepto de un chatbot que responde consultas de empleados sobre guías de P&C (vacaciones, licencias, nómina y beneficios). Combina una API en FastAPI, un RAG simple y la API de Claude.

## Cómo funciona

1. **Recuperación:** busca las 2 guías más parecidas a la pregunta con TF-IDF y similitud coseno (`rag.py`).
2. **Generación:** le pasa a Claude las guías y la pregunta, con un system prompt que le pide responder solo con esa información (`llm.py`).
3. **API:** expone endpoints REST, incluido uno con streaming SSE (`app.py`).

Sin clave de API corre en **modo demo**: en vez de redactar una respuesta, devuelve el fragmento recuperado.

## Estructura

| Archivo | Contenido |
| --- | --- |
| `guias.py` | Guías de ejemplo (base de conocimiento) |
| `rag.py` | Búsqueda de fragmentos relevantes |
| `llm.py` | Llamada a Claude (normal y en streaming) |
| `app.py` | API FastAPI: `POST /chat/{canal}` y `POST /chat/{canal}/stream` |
| `test_app.py` | Tests con `TestClient` |
| `eval.py` | Eval de recuperación y categoría sobre un golden set |

## Requisitos

- Python 3.11 o superior
- (Opcional) Clave de la API de Claude: [console.anthropic.com](https://console.anthropic.com)

## Cómo levantarlo

```bash
# 1. Crear y activar el entorno virtual
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. (Opcional) Configurar la clave de Claude
$env:ANTHROPIC_API_KEY="tu-clave"    # Windows PowerShell
export ANTHROPIC_API_KEY="tu-clave"  # Mac/Linux

# 4. Levantar la API
uvicorn app:app --reload
```

Abrir http://127.0.0.1:8000/docs y probar `POST /chat/teams` con:

```json
{ "texto": "¿Cómo cargo la licencia por estudio?" }
```

Canales válidos: `teams` y `web`. El idioma se cambia con la query `?idioma=en`.

## Tests y eval

```bash
pytest -q        # 5 tests de la API
python eval.py   # porcentaje de aciertos de recuperación y categoría
```

## Próximos pasos

- Pasar la búsqueda a Postgres con pgvector (búsqueda híbrida con RRF).
- Registrar trazas y experimentos en Langfuse.
- Evaluar las respuestas con Ragas (faithfulness).
