import logging

from fastapi import FastAPI

from app.api.routes import router
from app.core.config import settings
from app.core.logging import setup_logging

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.APP_NAME)

app.include_router(router)


@app.on_event("startup")
def on_startup() -> None:
    logger.info("Aplicacao '%s' iniciada (langfuse_enabled=%s)", settings.APP_NAME, settings.langfuse_enabled)


@app.get("/health")
def health_check():
    return {"status": "ok"}
