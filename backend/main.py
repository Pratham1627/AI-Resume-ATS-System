from fastapi import FastAPI

from backend.api.routes import router
from backend.core.config import (
    APP_TITLE,
    APP_VERSION,
    APP_DESCRIPTION
)

app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
    description=APP_DESCRIPTION
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "ATS Resume Analyzer API Running"
    }