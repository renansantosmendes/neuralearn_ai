from unittest.mock import MagicMock

import pytest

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


def test_ask_agent_with_messages_returns_llm_content(mocker):
    fake_response = MagicMock(content="resposta do llm", usage_metadata=None)
    fake_llm = MagicMock()
    fake_llm.invoke.return_value = fake_response

    mocker.patch.object(agent, "get_llm", return_value=fake_llm)
    mocker.patch.object(
        agent.langfuse, "get_prompt", return_value=MagicMock(prompt="prompt do sistema")
    )
    mocker.patch.object(agent, "get_langfuse_handler", return_value=None)

    messages = [
        {"role": "user", "content": "oi"},
        {"role": "assistant", "content": "ola, como posso ajudar?"},
        {"role": "user", "content": "qual a capital do Brasil?"},
    ]

    result = agent.ask_agent_with_messages(messages)

    assert result == "resposta do llm"
    sent_messages = fake_llm.invoke.call_args.args[0]
    assert sent_messages[0].type == "system"
    assert sent_messages[0].content == "prompt do sistema"
    assert [m.content for m in sent_messages[1:]] == [m["content"] for m in messages]
    assert sent_messages[1].type == "human"
    assert sent_messages[2].type == "ai"
    assert sent_messages[3].type == "human"


def test_ask_agent_with_messages_rejects_invalid_role(mocker):
    mocker.patch.object(
        agent.langfuse, "get_prompt", return_value=MagicMock(prompt="prompt do sistema")
    )

    messages = [{"role": "foo", "content": "oi"}]

    with pytest.raises(ValueError):
        agent.ask_agent_with_messages(messages)


def test_ask_agent_with_messages_requires_content(mocker):
    mocker.patch.object(
        agent.langfuse, "get_prompt", return_value=MagicMock(prompt="prompt do sistema")
    )

    messages = [{"role": "user"}]

    with pytest.raises(ValueError):
        agent.ask_agent_with_messages(messages)
