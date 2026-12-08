import sys
from pathlib import Path

# Permite executar este arquivo diretamente (python app/main.py ou F5/debugpy),
# situação em que o Python coloca apenas a pasta "app" no sys.path.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import uvicorn
from fastapi import FastAPI

from app.routers.user_router import user_router


app = FastAPI(
    title="Minha API",
    description="Backend Python com FastAPI e PostgreSQL",
    version="1.0.0"
)


app.include_router(user_router)


@app.get("/")
def home():
    return {
        "message": "API funcionando!"
    }


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=False)