from datetime import timedelta

import pytest


@pytest.mark.parametrize("ruta", ["/auth/me", "/auth/user_by_email?email=ana@ejemplo.com",
                                  "/auth/api/logic/progress", "/auth/api/logic/problem"])
def test_las_rutas_privadas_requieren_sesion(cliente, ruta):
    assert cliente.get(ruta).status_code == 401


def test_rechaza_una_sesion_vencida(cliente):
    from utils.auth_utils import create_access_token

    token = create_access_token({"sub": "ana@ejemplo.com"}, timedelta(seconds=-1))
    assert cliente.get("/auth/me", headers={"Authorization": f"Bearer {token}"}).status_code == 401


def test_no_expone_rutas_administrativas(cliente):
    assert cliente.post("/admin/reset-azure").status_code == 404


def test_cada_usuario_consulta_solo_su_cuenta(cliente, sesion):
    propia = cliente.get("/auth/user_by_email?email=ana@ejemplo.com", headers=sesion)
    assert propia.status_code == 200
    assert "no-debe-aparecer" not in propia.text
    assert cliente.get("/auth/user_by_email?email=luis@ejemplo.com", headers=sesion).status_code == 403


def test_calcula_el_progreso_por_dificultad(cliente, sesion):
    progreso = cliente.get("/auth/api/logic/progress", headers=sesion).json()
    assert progreso["total_solved"] == 3
    assert progreso["overall_average_grade"] == 7
    assert progreso["progress_by_difficulty"]["basico"] == {"solved_count": 2, "average_grade": 8.5}


def test_rechaza_una_dificultad_invalida(cliente, sesion):
    assert cliente.get("/auth/api/logic/problem?difficulty=imposible", headers=sesion).status_code == 400
