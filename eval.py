"""Eval mínima sobre un "golden set" de preguntas.

- Recuperación (se califica con código): ¿la guía esperada está entre las fuentes?
  Es la idea de context recall.
- Categoría (se califica con código): ¿la categoría de la mejor fuente es la esperada?
- El texto libre se calificaría con un juez LLM y una rúbrica (ver comentario al final).

Correr con:  python eval.py
"""
from rag import Buscador

GOLDEN = [
    {"pregunta": "¿Cuántos días de vacaciones tengo?", "guia": "vacaciones", "categoria": "vacaciones"},
    {"pregunta": "¿Cómo pido vacaciones en Workday?", "guia": "request-time-off", "categoria": "vacaciones"},
    {"pregunta": "¿Cómo cargo la licencia por estudio?", "guia": "licencia-estudio", "categoria": "licencias"},
    {"pregunta": "¿Cuándo depositan el sueldo?", "guia": "nomina", "categoria": "nómina"},
    {"pregunta": "¿Dónde bajo mi recibo de sueldo?", "guia": "nomina", "categoria": "nómina"},
    {"pregunta": "¿Tengo reintegro por cursos?", "guia": "beneficios", "categoria": "beneficios"},
]

buscador = Buscador()
aciertos_recup = aciertos_cat = 0

for caso in GOLDEN:
    fragmentos = buscador.buscar(caso["pregunta"], k=2)
    fuentes = [f["id"] for f in fragmentos]
    ok_recup = caso["guia"] in fuentes
    ok_cat = bool(fragmentos) and fragmentos[0]["categoria"] == caso["categoria"]
    aciertos_recup += ok_recup
    aciertos_cat += ok_cat
    marca = "OK " if ok_recup else "MAL"
    print(f"{marca} {caso['pregunta']:<40} -> {fuentes}")

n = len(GOLDEN)
print(f"\nRecuperación (guía esperada en top-2): {aciertos_recup}/{n} = {aciertos_recup / n:.0%}")
print(f"Categoría correcta (top-1):           {aciertos_cat}/{n} = {aciertos_cat / n:.0%}")

# Siguiente paso: para la respuesta en texto libre, usar un juez LLM con rúbrica
# (por ejemplo, la métrica Faithfulness de Ragas) y guardar los resultados como
# un dataset y un experimento por versión en Langfuse.
