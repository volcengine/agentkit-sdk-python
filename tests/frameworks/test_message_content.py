from types import SimpleNamespace

from agentkit.frameworks._common import chunk_to_text


def test_message_dict_preserves_all_text_blocks():
    blocks = [{"type": "text", "text": "north "}, {"type": "text", "text": "star"}]
    message = {"role": "assistant", "content": blocks}
    assert chunk_to_text(message) == chunk_to_text(SimpleNamespace(content=blocks)) == "north star"


def test_history_uses_only_latest_message_but_all_its_blocks():
    history = [
        {"role": "user", "content": "old question"},
        {"role": "assistant", "content": [{"text": "a"}, {"text": "b"}]},
    ]
    assert chunk_to_text({"messages": history}) == "ab"
    assert chunk_to_text(history) == "ab"
