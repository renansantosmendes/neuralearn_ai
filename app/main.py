import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.config import settings
from app.core.logging import setup_logging

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.APP_NAME)

if settings.cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
else:
    logger.warning("CORS_ORIGINS nao configurado - nenhuma origem cross-origin sera liberada")

app.include_router(router)


@app.on_event("startup")
def on_startup() -> None:
    logger.info("Aplicacao '%s' iniciada (langfuse_enabled=%s)", settings.APP_NAME, settings.langfuse_enabled)


@app.get("/health")
def health_check():
    return {"status": "ok"}
