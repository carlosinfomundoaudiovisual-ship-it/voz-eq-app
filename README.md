
# Voz EQ App (Mundo Audiovisual)

Backend con FastAPI + Demucs (aislamiento potente de voz) + ecualizador con tus parámetros.
Frontend con diseño oscuro/neón estilo Mundo Audiovisual.

## Backend

```bash
cd backend
# Crear entorno (recomendado Python 3.10 con pyenv)
python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

uvicorn main:app --reload
```

La API quedará en: `http://127.0.0.1:8000/procesar`

## Frontend

Abre `frontend/index.html` en tu navegador.

El archivo ya apunta a `http://127.0.0.1:8000/procesar`.
Solo asegúrate de que el backend está arrancado antes de pulsar "Procesar voz".
