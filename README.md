# Plataforma accesible · Servidor

<img src="docs/banner.svg" width="100%" alt="Plataforma para personas ciegas: acceso por voz, rostro o contraseña en braille.">

<p>
<img src="docs/tec/fastapi.svg" height="36" alt="FastAPI">
<img src="docs/tec/python.svg" height="36" alt="Python">
<img src="docs/tec/mongodb.svg" height="36" alt="MongoDB">
<img src="docs/tec/insightface.svg" height="36" alt="InsightFace">
<img src="docs/tec/resemblyzer.svg" height="36" alt="Resemblyzer">
<img src="docs/tec/gemini.svg" height="36" alt="Gemini">
<img src="docs/tec/aws.svg" height="36" alt="Amazon Polly">
<img src="docs/tec/azure.svg" height="36" alt="Azure">
</p>

[![Pruebas](https://github.com/Aless0307/aula-accesible-api/actions/workflows/pruebas.yml/badge.svg)](https://github.com/Aless0307/aula-accesible-api/actions/workflows/pruebas.yml)

## Descripción

Servidor de una plataforma web para que personas ciegas practiquen lógica de programación. El sistema lee cada problema en voz alta, recibe la respuesta hablada y la evalúa con un modelo de lenguaje, que devuelve una explicación y una calificación.

La interfaz se encuentra en [aula-accesible-web](https://github.com/Aless0307/aula-accesible-web).

## Métodos de autenticación

| Método                | Procesamiento en el servidor                                                               |
| :-------------------- | :----------------------------------------------------------------------------------------- |
| Voz                   | Reducción de ruido, obtención de un vector con Resemblyzer y comparación con el registrado |
| Rostro                | Obtención de un vector facial con InsightFace y comparación con el registrado              |
| Contraseña en braille | Validación de la contraseña que la interfaz traduce a partir de los puntos dictados        |

Los tres métodos entregan un token JWT. Las fotografías y grabaciones se almacenan en Azure Blob Storage.

## Evaluación de ejercicios

1. Se selecciona un problema que la persona no haya resuelto, según la dificultad elegida.
2. La respuesta transcrita se envía a Gemini con instrucciones para evaluar el razonamiento y tolerar errores de transcripción.
3. El servidor valida el formato de la respuesta del modelo y limita la calificación al intervalo de 0 a 10.
4. El resultado se guarda y se incluye en el promedio por dificultad.

## Rutas principales

| Ruta                                 | Función                                      |
| :----------------------------------- | :------------------------------------------- |
| `POST /auth/register`                | Registro con voz y fotografía opcionales     |
| `POST /auth/login`                   | Acceso con contraseña                        |
| `POST /auth/login-voice`             | Acceso por voz                               |
| `POST /auth/login_face`              | Acceso por rostro                            |
| `GET /auth/api/logic/problem`        | Problema pendiente, con filtro de dificultad |
| `POST /auth/api/logic/submit_answer` | Evaluación de la respuesta                   |
| `GET /auth/api/logic/progress`       | Progreso y promedios                         |
| `POST /auth/api/logic/tts`           | Lectura en voz alta                          |

La documentación interactiva se consulta en `http://localhost:8003/docs`.

## Instalación

Requiere Python 3.11, `ffmpeg` y una base de datos MongoDB.

```bash
cp .env.example .env
pip install -r requirements.txt
uvicorn main:app --reload --port 8003
```

El repositorio incluye un `Dockerfile`. Actualmente el servicio no está publicado.

## Pruebas

```bash
pip install -r pruebas/requirements.txt
pytest pruebas
```

Las pruebas sustituyen los modelos y los servicios externos, por lo que no requieren credenciales. Comprueban el registro, el acceso con el rostro, la protección de las rutas, el vencimiento de la sesión, el cálculo del progreso, los archivos temporales y la interpretación de las respuestas de Gemini.

## Estructura

| Ruta                    | Contenido                                   |
| :---------------------- | :------------------------------------------ |
| `auth.py`               | Registro e inicio de sesión                 |
| `voice_processing.py`   | Procesamiento y comparación de voz          |
| `face_model.py`         | Modelo de reconocimiento facial             |
| `mongodb_client.py`     | Usuarios, problemas y respuestas            |
| `azure_storage.py`      | Fotografías y grabaciones                   |
| `routers/logic.py`      | Problemas, lectura en voz alta y evaluación |
| `utils/gemini_utils.py` | Evaluación de respuestas con Gemini         |
| `scripts/`              | Generación de los audios de la interfaz     |

## Limitaciones

- El acceso por voz y por rostro no incluye detección de grabaciones ni de fotografías; no debe ser el único método para proteger información sensible.
- Las contraseñas se almacenan con SHA-256. Para un uso real debe emplearse un algoritmo específico, como bcrypt o Argon2.
- La calificación proviene de un modelo de lenguaje y puede contener errores.

## Autor

Alessandro Atilano Hernández · 2025 · [GitHub](https://github.com/Aless0307)
