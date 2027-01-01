"""Sustituye los servicios externos y los modelos para probar el servidor sin credenciales."""
import os
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from bson import ObjectId

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.update(SECRET_KEY="clave-de-prueba", GEMINI_API_KEY="prueba", MONGODB_URI="mongodb://localhost")

for modulo in (
    "azure_storage", "boto3", "cv2", "face_model", "face_recognition", "google", "google.cloud",
    "google.generativeai", "google.oauth2", "insightface", "insightface.app", "librosa", "mongodb_client",
    "noisereduce", "numpy", "onnxruntime", "pydub", "pydub.silence", "resemblyzer", "scipy", "scipy.spatial",
    "scipy.spatial.distance", "soundfile",
):
    sys.modules[modulo] = MagicMock()
sys.modules["google"].generativeai = sys.modules["google.generativeai"]

USUARIO = {
    "_id": ObjectId(),
    "email": "ana@ejemplo.com",
    "username": "Ana",
    "password": "no-debe-aparecer",
    "ejercicios": [
        {"problem_difficulty": "basico", "llm_grade": 8},
        {"problem_difficulty": "basico", "llm_grade": 9},
        {"problem_difficulty": "avanzado", "llm_grade": 4},
        {"problem_difficulty": "desconocido", "llm_grade": 10},
    ],
}
sys.modules["mongodb_client"].MongoDBClient.return_value.get_user_by_email.side_effect = (
    lambda correo: USUARIO if correo == USUARIO["email"] else None
)


@pytest.fixture
def cliente():
    from fastapi.testclient import TestClient
    from main import app

    return TestClient(app)


@pytest.fixture
def sesion():
    from utils.auth_utils import create_access_token

    return {"Authorization": f"Bearer {create_access_token({'sub': USUARIO['email']})}"}
