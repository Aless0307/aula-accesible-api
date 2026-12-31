# Plataforma para personas ciegas · Servidor

<img src="docs/banner.svg" width="100%" alt="Plataforma para personas ciegas: se entra con la voz, el rostro o una contraseña en braille.">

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

El servidor de una web para que personas ciegas practiquen lógica de programación. La página lee el problema en voz alta, la persona responde hablando y una IA le explica qué estuvo bien, qué falló y le pone calificación.

La interfaz está en [daw_frontend](https://github.com/Aless0307/daw_frontend).

## Cómo se inicia sesión sin ver la pantalla

| Forma | Qué hace el servidor |
|:--|:--|
| Voz | Limpia el ruido, convierte el audio en un vector con Resemblyzer y lo compara con el del registro |
| Rostro | Obtiene el vector de la cara con InsightFace y lo compara con el guardado |
| Contraseña en braille | La página traduce los puntos a letras y aquí se valida como una contraseña normal |

En los tres casos se entrega un JWT. Las fotos y grabaciones se guardan en Azure Blob Storage.

## Estructura

| Archivo | Contenido |
|:--|:--|
| `auth.py` | Registro e inicio de sesión |
| `voice_processing.py` | Limpieza del audio y comparación de voces |
| `face_model.py` | Reconocimiento de rostro |
| `routers/logic.py` | Problemas, lectura en voz alta y calificación |
| `utils/gemini_utils.py` | Evaluación de las respuestas con Gemini |
| `scripts/` | Generan los audios que usa la página |

## Cómo correrlo

Requiere Python 3.11 y `ffmpeg`.

```bash
cp .env.example .env        # llena tus claves
pip install -r requirements.txt
uvicorn main:app --reload --port 8003
```

También hay un `Dockerfile`. El servidor que estaba en Railway ya no está activo.
