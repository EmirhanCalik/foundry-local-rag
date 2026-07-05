import sys
from src.llm import generate_chitchat_reply


class _FakeMessage:
    def __init__(self, content):
        self.content = content


class _FakeChoice:
    def __init__(self, content):
        self.message = _FakeMessage(content)


class _FakeResponse:
    def __init__(self, content):
        self.choices = [_FakeChoice(content)]


class _FakeChatClient:
    def __init__(self, canned_content):
        self.canned_content = canned_content
        self.last_messages = None

    def complete_chat(self, messages):
        self.last_messages = messages
        return _FakeResponse(self.canned_content)


def test_sentinel_returns_none():
    client = _FakeChatClient("NEEDS_KNOWLEDGE_BASE")
    result = generate_chitchat_reply(client, "What is the refund policy?")
    assert result is None, f"expected None, got {result!r}"


def test_sentinel_is_case_and_whitespace_insensitive():
    client = _FakeChatClient("  needs_knowledge_base  ")
    result = generate_chitchat_reply(client, "What is the refund policy?")
    assert result is None, f"expected None, got {result!r}"


def test_natural_reply_is_returned_as_is():
    client = _FakeChatClient("Merhaba! Nasıl yardımcı olabilirim?")
    result = generate_chitchat_reply(client, "selam")
    assert result == "Merhaba! Nasıl yardımcı olabilirim?", f"got {result!r}"


def test_question_is_sent_to_the_model():
    client = _FakeChatClient("hi there")
    generate_chitchat_reply(client, "merhaba")
    user_messages = [m["content"] for m in client.last_messages if m["role"] == "user"]
    assert "merhaba" in user_messages, f"question not forwarded: {client.last_messages!r}"


def test_think_block_is_stripped_from_natural_reply():
    client = _FakeChatClient("<think>the user said selam, greet back</think>\n\nSelam!")
    result = generate_chitchat_reply(client, "selam")
    assert result == "Selam!", f"got {result!r}"


def test_sentinel_wrapped_in_think_block_returns_none():
    client = _FakeChatClient("<think>this needs the knowledge base</think>NEEDS_KNOWLEDGE_BASE")
    result = generate_chitchat_reply(client, "What is the refund policy?")
    assert result is None, f"expected None, got {result!r}"


def test_unterminated_think_block_returns_none():
    client = _FakeChatClient("<think>going around in circles and never finishing...")
    result = generate_chitchat_reply(client, "Rag mimarisini anlatır mısın?")
    assert result is None, f"expected None, got {result!r}"


if __name__ == "__main__":
    tests = [
        test_sentinel_returns_none,
        test_sentinel_is_case_and_whitespace_insensitive,
        test_natural_reply_is_returned_as_is,
        test_question_is_sent_to_the_model,
        test_think_block_is_stripped_from_natural_reply,
        test_sentinel_wrapped_in_think_block_returns_none,
        test_unterminated_think_block_returns_none,
    ]
    failures = 0
    for t in tests:
        try:
            t()
            print(f"PASS: {t.__name__}")
        except AssertionError as e:
            failures += 1
            print(f"FAIL: {t.__name__}: {e}")
    if failures:
        sys.exit(1)
    print("All tests passed.")
