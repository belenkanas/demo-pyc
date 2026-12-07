"""Recuperación (la "R" de RAG) con TF-IDF y similitud coseno.

En el proyecto real esto sería pgvector con embeddings + full-text y RRF.
Acá se usa TF-IDF porque no necesita base de datos ni claves.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from guias import GUIAS


class Buscador:
    def __init__(self, guias=GUIAS):
        self.guias = guias
        self.vectorizador = TfidfVectorizer()
        self.matriz = self.vectorizador.fit_transform(g["texto"] for g in guias)

    def buscar(self, pregunta: str, k: int = 2) -> list[dict]:
        """Devuelve los k fragmentos más parecidos a la pregunta, con su puntaje."""
        vector = self.vectorizador.transform([pregunta])
        puntajes = cosine_similarity(vector, self.matriz)[0]
        orden = puntajes.argsort()[::-1][:k]
        return [
            {**self.guias[i], "puntaje": round(float(puntajes[i]), 3)}
            for i in orden
            if puntajes[i] > 0
        ]
