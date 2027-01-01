import asyncio
from types import SimpleNamespace

import pytest


@pytest.fixture
def evaluar(monkeypatch):
    from utils import gemini_utils

    def ejecutar(texto):
        modelo = SimpleNamespace(generate_content=lambda _: SimpleNamespace(text=texto))
        monkeypatch.setattr(gemini_utils.genai, "GenerativeModel", lambda **_: modelo, raising=False)
        return asyncio.run(gemini_utils.get_gemini_feedback("Problema", "Respuesta"))

    return ejecutar


@pytest.mark.parametrize("texto, calificacion", [
    ('{"analysis": "Bien", "grade": 8}', 8),
    ('```json\n{"analysis": "Bien", "grade": 7.6}\n```', 8),
    ('{"analysis": "Bien", "grade": 15}', 10),
    ('{"analysis": "Mal", "grade": -3}', 0),
    ("Texto sin formato", 0),
    ('{"analysis": "Falta la calificación"}', 0),
])
def test_interpreta_la_respuesta_del_modelo(evaluar, texto, calificacion):
    resultado = evaluar(texto)
    assert resultado["grade"] == calificacion
    assert resultado["analysis"]
