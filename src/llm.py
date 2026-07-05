CHITCHAT_SENTINEL = "NEEDS_KNOWLEDGE_BASE"


def generate_chitchat_reply(chitchat_client, question: str) -> str | None:
    messages = [
        {
            "role": "system",
            "content": (
                "You are a friendly assistant having a casual conversation. "
                "If the user's message is a greeting or everyday small talk "
                "(e.g. 'hi', 'hello', 'how are you', 'selam', 'merhaba', 'nasılsın'), "
                "reply naturally and briefly, in the same language the user wrote in. "
                "If the user's message is a real question that requires factual or "
                "document-based information to answer, respond with EXACTLY this "
                f"single word and nothing else: {CHITCHAT_SENTINEL}"
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = chitchat_client.complete_chat(messages)
    reply = response.choices[0].message.content.strip()

    if reply.upper() == CHITCHAT_SENTINEL:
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
