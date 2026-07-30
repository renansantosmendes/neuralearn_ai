import logging

from fastapi import APIRouter, HTTPException

from app.agent.agent import ask_agent, ask_agent_with_messages
from app.api.schemas import AnswerResponse, ChatRequest, QuestionRequest

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/agent", tags=["agent"])


@router.post("/ask", response_model=AnswerResponse)
def ask(request: QuestionRequest) -> AnswerResponse:
    logger.info("POST /agent/ask - question_length=%d", len(request.question))
    try:
        answer = ask_agent(request.question)
    except Exception:
        logger.exception("Erro ao processar pergunta no endpoint /agent/ask")
        raise HTTPException(status_code=500, detail="Erro ao processar a pergunta")

    return AnswerResponse(answer=answer)


@router.post("/chat", response_model=AnswerResponse)
def chat(request: ChatRequest) -> AnswerResponse:
    logger.info("POST /agent/chat - messages_count=%d", len(request.messages))
    try:
        answer = ask_agent_with_messages(request.messages)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception:
        logger.exception("Erro ao processar mensagens no endpoint /agent/chat")
        raise HTTPException(status_code=500, detail="Erro ao processar as mensagens")

    return AnswerResponse(answer=answer)
