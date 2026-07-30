import logging
import time
import uuid

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from app.core.config import settings
from app.core.tracing import get_langfuse_handler

from langfuse import Langfuse

langfuse = Langfuse()

logger = logging.getLogger(__name__)


def get_llm() -> ChatOpenAI:
    logger.debug("Criando instância do ChatOpenAI (model=%s)", settings.OPENAI_MODEL)
    return ChatOpenAI(
        model=settings.OPENAI_MODEL,
        api_key=settings.OPENAI_API_KEY
    )


def ask_agent(question: str) -> str:
    trace_id = str(uuid.uuid4())
    logger.info("[%s] Pergunta recebida: %s", trace_id, question)

    llm = get_llm()
    messages = [
        SystemMessage(content=langfuse.get_prompt("neuralearn_ai_system_prompt").prompt),
        HumanMessage(content=question),
    ]

    callbacks = []
    handler = get_langfuse_handler()
    if handler:
        callbacks.append(handler)
    else:
        logger.debug("[%s] Executando sem tracing do Langfuse", trace_id)

    start = time.perf_counter()
    try:
        response = llm.invoke(
            messages,
            config={
                "callbacks": callbacks,
                "metadata": {"langfuse_session_id": trace_id},
            },
        )
    except Exception:
        logger.exception("[%s] Falha ao chamar o LLM", trace_id)
        raise

    elapsed_ms = (time.perf_counter() - start) * 1000
    logger.info(
        "[%s] Resposta recebida em %.1fms (tokens=%s)",
        trace_id,
        elapsed_ms,
        getattr(response, "usage_metadata", None),
    )

    return response.content
