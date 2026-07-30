import logging

from langfuse.callback import CallbackHandler

from app.core.config import settings

logger = logging.getLogger(__name__)


def get_langfuse_handler() -> CallbackHandler | None:
    if not settings.langfuse_enabled:
        logger.debug("Langfuse desabilitado: chaves publica/secreta nao configuradas")
        return None

    return CallbackHandler(
        public_key=settings.LANGFUSE_PUBLIC_KEY,
        secret_key=settings.LANGFUSE_SECRET_KEY,
        host=settings.LANGFUSE_HOST,
    )
