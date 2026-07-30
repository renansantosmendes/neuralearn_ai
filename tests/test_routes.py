from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ask_endpoint_returns_answer(mocker):
    mocker.patch("app.api.routes.ask_agent", return_value="resposta simulada")

    response = client.post("/agent/ask", json={"question": "oi"})

    assert response.status_code == 200
    assert response.json() == {"answer": "resposta simulada"}


def test_ask_endpoint_returns_500_on_agent_error(mocker):
    mocker.patch("app.api.routes.ask_agent", side_effect=RuntimeError("boom"))

    response = client.post("/agent/ask", json={"question": "oi"})

    assert response.status_code == 500


def test_ask_endpoint_requires_question_field():
    response = client.post("/agent/ask", json={})

    assert response.status_code == 422
