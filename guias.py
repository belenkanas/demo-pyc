"""Guías de ejemplo de P&C (la "base de conocimiento" del RAG)."""

GUIAS = [
    {
        "id": "vacaciones",
        "categoria": "vacaciones",
        "texto": "Cada empleado tiene 20 días hábiles de vacaciones por año. "
                 "Las vacaciones se solicitan con al menos 15 días de anticipación.",
    },
    {
        "id": "request-time-off",
        "categoria": "vacaciones",
        "texto": "Para pedir vacaciones en Workday: entrar a Workday, buscar la tarea "
                 "Request Time Off, elegir las fechas, seleccionar el tipo de licencia y enviar. "
                 "El líder recibe la solicitud para aprobarla.",
    },
    {
        "id": "licencia-estudio",
        "categoria": "licencias",
        "texto": "La licencia por estudio da hasta 10 días por año para rendir exámenes. "
                 "Se carga en Workday con Request Time Off, tipo Licencia por estudio, "
                 "y se adjunta la constancia del examen.",
    },
    {
        "id": "nomina",
        "categoria": "nómina",
        "texto": "El sueldo se deposita el último día hábil de cada mes. "
                 "El recibo de sueldo se descarga desde Workday, en la sección Pay.",
    },
    {
        "id": "beneficios",
        "categoria": "beneficios",
        "texto": "Los beneficios incluyen seguro médico, almuerzo subsidiado y un "
                 "reintegro anual para cursos de formación.",
    },
]
