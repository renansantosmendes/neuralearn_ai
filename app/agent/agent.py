import logging
import time
import uuid

from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage

from app.core.config import settings
from app.core.tracing import get_langfuse_handler

from langfuse import Langfuse

langfuse = Langfuse()

logger = logging.getLogger(__name__)

ROLE_TO_MESSAGE_CLASS = {
    "system": SystemMessage,
    "user": HumanMessage,
    "assistant": AIMessage,
}


def get_llm() -> ChatOpenAI:
    logger.debug("Criando instância do ChatOpenAI (model=%s)", settings.OPENAI_MODEL)
    return ChatOpenAI(
        model=settings.OPENAI_MODEL,
        api_key=settings.OPENAI_API_KEY
    )


def _get_system_message() -> SystemMessage:
    return SystemMessage(content=langfuse.get_prompt("neuralearn_ai_system_prompt").prompt)


def _parse_messages(messages: list[dict]) -> list[BaseMessage]:
    parsed = []
    for message in messages:
        role = message.get("role")
        content = message.get("content")

        if role not in ROLE_TO_MESSAGE_CLASS:
            raise ValueError(f"role invalida: {role!r}. Use 'system', 'user' ou 'assistant'")
        if content is None:
            raise ValueError("cada mensagem precisa do campo 'content'")

        parsed.append(ROLE_TO_MESSAGE_CLASS[role](content=content))

    return parsed


def _invoke_llm(messages: list[BaseMessage], trace_id: str) -> BaseMessage:
    llm = get_llm()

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

    return response


def ask_agent(question: str) -> str:
    trace_id = str(uuid.uuid4())
    logger.info("[%s] Pergunta recebida: %s", trace_id, question)

    messages = [
        _get_system_message(),
        HumanMessage(content=question),
    ]

    response = _invoke_llm(messages, trace_id)
    return response.content


def ask_agent_with_messages(messages: list[dict]) -> str:
    trace_id = str(uuid.uuid4())
    logger.info("[%s] Lista de mensagens recebida (total=%d)", trace_id, len(messages))

    parsed_messages = [_get_system_message(), *_parse_messages(messages)]
    response = _invoke_llm(parsed_messages, trace_id)
    return response.content
