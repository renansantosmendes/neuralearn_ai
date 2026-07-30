from pydantic import BaseModel


class QuestionRequest(BaseModel):
    question: str


class ChatRequest(BaseModel):
    messages: list[dict]

    model_config = {
        "json_schema_extra": {
            "example": {
                "messages": [
                    {"role": "system", "content": "Voce e um assistente que tira duvidas dos usuarios de forma clara e objetiva."},
                    {"role": "user", "content": "Qual a capital do Brasil?"},
                    {"role": "assistant", "content": "A capital do Brasil e Brasilia."},
                    {"role": "user", "content": "E qual e a populacao dela?"},
                ]
            }
        }
    }


class AnswerResponse(BaseModel):
    answer: str
