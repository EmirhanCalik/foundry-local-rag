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
                "Always cite which document (source) your answer comes from."
            )
        },
        {
            "role": "user",
            "content": f"Context:\n{context_text}\n\nQuestion: {question}"
        }
    ]

    response = chat_client.complete_chat(messages)
    return response.choices[0].message.content
