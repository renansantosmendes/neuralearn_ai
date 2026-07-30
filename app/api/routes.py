import logging

from fastapi import APIRouter, HTTPException

from app.agent.agent import ask_agent
from app.api.schemas import AnswerResponse, QuestionRequest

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
