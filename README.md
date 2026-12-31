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

## Descripción

Servidor de una plataforma web para que personas ciegas practiquen lógica de programación. El sistema lee cada problema en voz alta, recibe la respuesta hablada y la evalúa con un modelo de lenguaje, que devuelve una explicación y una calificación.

La interfaz se encuentra en [plataforma-accesible-frontend](https://github.com/Aless0307/plataforma-accesible-frontend).

## Métodos de autenticación

| Método | Procesamiento en el servidor |
|:--|:--|
| Voz | Reducción de ruido, obtención de un vector con Resemblyzer y comparación con el registrado |
| Rostro | Obtención de un vector facial con InsightFace y comparación con el registrado |
| Contraseña en braille | Validación de la contraseña que la interfaz traduce a partir de los puntos dictados |

Los tres métodos entregan un token JWT. Las fotografías y grabaciones se almacenan en Azure Blob Storage.

## Estructura del proyecto

| Ruta | Contenido |
|:--|:--|
| `auth.py` | Registro e inicio de sesión |
| `voice_processing.py` | Procesamiento y comparación de voz |
| `face_model.py` | Reconocimiento facial |
| `routers/logic.py` | Problemas, lectura en voz alta y evaluación |
| `utils/gemini_utils.py` | Evaluación de respuestas con Gemini |
| `scripts/` | Generación de los audios de la interfaz |

## Instalación

Requisitos: Python 3.11 y `ffmpeg`.

```bash
cp .env.example .env
pip install -r requirements.txt
uvicorn main:app --reload --port 8003
```

El repositorio incluye un `Dockerfile`. Actualmente el servicio no está publicado.

## Autor

Alessandro Atilano Hernández · [GitHub](https://github.com/Aless0307)
