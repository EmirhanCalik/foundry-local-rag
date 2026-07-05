import re

CHITCHAT_SENTINEL = "NEEDS_KNOWLEDGE_BASE"

_THINK_BLOCK_RE = re.compile(r"<think>.*?</think>", re.IGNORECASE | re.DOTALL)
_THINK_OPEN_RE = re.compile(r"<think>", re.IGNORECASE)


def _strip_think_block(text: str) -> str | None:
    stripped = _THINK_BLOCK_RE.sub("", text)
    if _THINK_OPEN_RE.search(stripped):
        # Model got stuck reasoning and never closed the <think> block
        # (e.g. hit a token limit mid-thought) -- no usable reply.
        return None
    return stripped.strip()


def generate_chitchat_reply(chitchat_client, question: str) -> str | None:
    messages = [
        {
            "role": "system",
            "content": (
                "You are an intent router for a Q&A chatbot. You do NOT answer factual, "
                "technical, or topic-specific questions yourself, even if you know the answer.\n\n"
                "Rule 1: If the user's message is ONLY casual small talk with no informational "
                "request (greetings like 'hi', 'selam', 'merhaba', asking how you are, thanks, "
                "goodbye), reply naturally and briefly in the same language the user used.\n\n"
                "Rule 2: If the user's message asks about ANY specific topic, concept, "
                "technology, fact, or definition (e.g. 'what is X', 'how does X work', "
                "'what is X used for'), you must NOT answer it yourself. Instead output "
                f"EXACTLY this and nothing else: {CHITCHAT_SENTINEL}\n\n"
                "Examples:\n"
                "User: selam -> Selam! Nasıl yardımcı olabilirim?\n"
                f"User: What is RAG? -> {CHITCHAT_SENTINEL}\n"
                f"User: Embedding modeli ne işe yarar? -> {CHITCHAT_SENTINEL}\n"
                "User: teşekkürler -> Rica ederim!\n"
                f"User: RAG nasıl çalışır? -> {CHITCHAT_SENTINEL}"
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = chitchat_client.complete_chat(messages)
    reply = _strip_think_block(response.choices[0].message.content)

    if reply is None or CHITCHAT_SENTINEL in reply.upper():
        return None
    return reply


def generate_answer(chat_client, question: str, context_chunks: list[dict]) -> str:
    if not context_chunks:
        return "I don't have enough information in my knowledge base to answer that question."

    context_text = "\n\n---\n\n".join(
        f"[Source: {c['source']}]\n{c['content']}" for c in context_chunks
    )

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant. Answer the user's question using ONLY "
                "the provided context below. If the answer is not found in the context, "
                "say exactly: 'I don't have that information in my knowledge base.' "
                "Always cite which document (source) your answer comes from. "
                "Always reply in the same language the user's question is written in "
                "(e.g. if the question is in Turkish, answer in Turkish), even though "
                "the context below is in English."
            )
        },
        {
            "role": "user",
            "content": f"Context:\n{context_text}\n\nQuestion: {question}"
        }
    ]

    response = chat_client.complete_chat(messages)
    return response.choices[0].message.content
