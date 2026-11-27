# neuralearn_ai

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-0.115.6-009688?logo=fastapi&logoColor=white) ![uvicorn](https://img.shields.io/badge/uvicorn-0.34.0-499848) ![LangChain](https://img.shields.io/badge/LangChain-0.3.14-1C3C3C?logo=langchain&logoColor=white) ![langchain-openai](https://img.shields.io/badge/langchain--openai-0.3.0-1C3C3C?logo=langchain&logoColor=white) ![Langfuse](https://img.shields.io/badge/Langfuse-2.60.0-000000) ![pytest](https://img.shields.io/badge/pytest-8.3.4-0A9EDC?logo=pytest&logoColor=white) ![Pydantic](https://img.shields.io/badge/Pydantic-2.10.4-E92063?logo=pydantic&logoColor=white) ![Vercel](https://img.shields.io/badge/Vercel-deploy-000000?logo=vercel&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?logo=githubactions&logoColor=white)

API para um agente de perguntas e respostas, construída com FastAPI e LangChain (OpenAI), com logging estruturado e tracing das chamadas ao LLM via Langfuse.

## Stack

- FastAPI
- LangChain + langchain-openai
- Langfuse (tracing/observabilidade)
- Pytest (testes)

## Estrutura

```
app/
  main.py          # entrypoint FastAPI
  core/             # config, logging e tracing
  agent/            # logica do agente (LLM)
  api/              # rotas e schemas
tests/              # testes automatizados
```

## Configuração

Copie `.env.example` para `.env` e preencha as variáveis:

```
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
LANGFUSE_PUBLIC_KEY=
LANGFUSE_SECRET_KEY=
LANGFUSE_HOST=https://cloud.langfuse.com
CORS_ORIGINS=
```

`CORS_ORIGINS` é uma lista de origens separadas por vírgula liberadas para chamar a API a partir do browser (ex.: `https://meusite.vercel.app,http://localhost:3000`). Sem essa variável, nenhuma origem cross-origin é liberada e o `fetch` do frontend falha com erro de CORS.

## Rodando localmente

```bash
python -m venv venv
source venv/Scripts/activate   # Windows: venv\Scripts\Activate.ps1
pip install -r requirements.txt

uvicorn app.main:app --reload
```

A API sobe em `http://127.0.0.1:8000`.

- `GET /health` — healthcheck
- `POST /agent/ask` — envia `{"question": "..."}` e recebe `{"answer": "..."}`

## Testes

```bash
pip install -r requirements-dev.txt
pytest -v
```

O CI (GitHub Actions, em `.github/workflows/ci.yml`) roda os testes a cada push/PR na `main`.

## Deploy

Configuração pronta para Vercel (`vercel.json`). Defina as variáveis de ambiente no dashboard do projeto antes do deploy.

## Architecture overview

```mermaid
flowchart LR
    repo["neuralearn_ai"]
    repo --> d0["app/"]
    repo --> d1["tests/"]
```
