"""Registro y acceso con el rostro. Los modelos y Azure están simulados."""
import asyncio
import time
from types import SimpleNamespace

import pytest

FOTO = {"face_photo": ("foto.jpg", b"imagen", "image/jpeg")}


@pytest.fixture
def auth(monkeypatch, tmp_path):
    import auth as modulo

    registrada = tmp_path / "registrada.jpg"
    registrada.write_bytes(b"imagen")
    usuario = {"email": "ana@ejemplo.com", "username": "Ana", "face_url": "https://ejemplo.com/ana.jpg"}
    monkeypatch.setattr(modulo, "mongo_client", SimpleNamespace(
        get_user_by_email=lambda correo: usuario if correo == usuario["email"] else None,
        create_user=lambda **_: True,
    ))
    monkeypatch.setattr(modulo, "download_image", lambda _url: str(registrada))
    return modulo


def test_la_foto_es_opcional_en_el_registro(cliente, auth):
    datos = {"email": "nueva@ejemplo.com", "username": "Nueva", "password": "clave-de-prueba"}
    respuesta = cliente.post("/auth/register", data=datos)
    assert respuesta.status_code == 200, respuesta.text
    assert respuesta.json()["face_url"] is None
    assert respuesta.json()["access_token"]


@pytest.mark.parametrize("resultado, estado", [
    ((True, 91.0, 0.1), 200),
    ((False, 20.0, 0.1), 401),
    ((False, None, None), 400),
])
def test_acceso_con_el_rostro(cliente, auth, monkeypatch, resultado, estado):
    monkeypatch.setattr(auth, "compare_faces_arcface", lambda *_: resultado)
    respuesta = cliente.post("/auth/login_face", data={"email": "ana@ejemplo.com"}, files=FOTO)
    assert respuesta.status_code == estado, respuesta.text
    assert ("access_token" in respuesta.json()) == (estado == 200)


def test_una_foto_sin_rostro_no_coincide(auth, monkeypatch, tmp_path):
    foto = tmp_path / "foto.jpg"
    foto.write_bytes(b"imagen")
    monkeypatch.setattr(auth, "preprocess_image", lambda imagen: imagen)
    monkeypatch.setattr(auth, "face_analyzer", SimpleNamespace(get=lambda _: []))
    assert auth.compare_faces_arcface(str(foto), str(foto)) == (False, None, None)
    assert auth.compare_faces_arcface("no-existe.jpg", str(foto)) == (False, None, None)


def test_registrar_la_voz_requiere_sesion(cliente):
    rutas = [r for r in cliente.get("/openapi.json").json()["paths"] if r.endswith("/register-voice")]
    assert len(rutas) == 1
    audio = {"voice_recording": ("voz.wav", b"audio", "audio/wav")}
    assert cliente.post(rutas[0], files=audio).status_code == 401


def test_la_evaluacion_no_detiene_el_servidor(monkeypatch):
    from utils import gemini_utils

    def generar(_):
        time.sleep(0.3)
        return SimpleNamespace(text='{"analysis": "Bien", "grade": 8}')

    monkeypatch.setattr(
        gemini_utils.genai, "GenerativeModel", lambda **_: SimpleNamespace(generate_content=generar), raising=False
    )

    async def principal():
        tarea = asyncio.create_task(gemini_utils.get_gemini_feedback("Problema", "Respuesta"))
        await asyncio.sleep(0.05)
        assert not tarea.done()
        return await tarea

    assert asyncio.run(principal())["grade"] == 8
