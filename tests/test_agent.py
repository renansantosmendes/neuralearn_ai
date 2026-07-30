from unittest.mock import MagicMock

from app.agent import agent


def test_ask_agent_returns_llm_content(mocker):
    fake_response = MagicMock(content="resposta do llm", usage_metadata=None)
    fake_llm = MagicMock()
    fake_llm.invoke.return_value = fake_response

    mocker.patch.object(agent, "get_llm", return_value=fake_llm)
    mocker.patch.object(
        agent.langfuse, "get_prompt", return_value=MagicMock(prompt="prompt do sistema")
    )
    mocker.patch.object(agent, "get_langfuse_handler", return_value=None)

    result = agent.ask_agent("qual a capital do Brasil?")

    assert result == "resposta do llm"
    fake_llm.invoke.assert_called_once()


def test_ask_agent_sends_question_as_human_message(mocker):
    fake_response = MagicMock(content="ok", usage_metadata=None)
    fake_llm = MagicMock()
    fake_llm.invoke.return_value = fake_response

    mocker.patch.object(agent, "get_llm", return_value=fake_llm)
    mocker.patch.object(
        agent.langfuse, "get_prompt", return_value=MagicMock(prompt="prompt do sistema")
    )
    mocker.patch.object(agent, "get_langfuse_handler", return_value=None)

    agent.ask_agent("pergunta do usuario")

    messages = fake_llm.invoke.call_args.args[0]
    assert messages[0].content == "prompt do sistema"
    assert messages[1].content == "pergunta do usuario"


def test_ask_agent_propagates_llm_errors(mocker):
    fake_llm = MagicMock()
    fake_llm.invoke.side_effect = RuntimeError("falha na chamada ao llm")

    mocker.patch.object(agent, "get_llm", return_value=fake_llm)
    mocker.patch.object(
        agent.langfuse, "get_prompt", return_value=MagicMock(prompt="prompt do sistema")
    )
    mocker.patch.object(agent, "get_langfuse_handler", return_value=None)

    try:
        agent.ask_agent("pergunta")
        assert False, "deveria ter levantado RuntimeError"
    except RuntimeError:
        pass
