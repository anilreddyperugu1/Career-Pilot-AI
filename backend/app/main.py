from fastapi import FastAPI

from app.api.health import router as health_router
from app.config.constants import (
    APP_NAME,
    PROJECT_VERSION,
    API_PREFIX
)

app = FastAPI(
    title=APP_NAME,
    version=PROJECT_VERSION
)

@app.get("/")
def root():
    return {
        "application": APP_NAME,
        "version": PROJECT_VERSION,
        "status": "running"
    }

app.include_router(
    health_router,
    prefix=API_PREFIX
)