from foundry_local import FoundryLocalManager

CHAT_MODEL = "phi-3.5-mini"

_chat_manager: FoundryLocalManager | None = None


def _get_manager() -> FoundryLocalManager:
    global _chat_manager
    if _chat_manager is None:
        print(f"[LLM] Loading model '{CHAT_MODEL}' (first load may take a moment)...")
        _chat_manager = FoundryLocalManager(CHAT_MODEL)
        print("[LLM] Model ready.")
    return _chat_manager


def generate_answer(question: str, context_chunks: list[dict]) -> str:
    if not context_chunks:
        return "I don't have enough information in my knowledge base to answer that question."

    context_text = "\n\n---\n\n".join(
        f"[Source: {c['source']}]\n{c['content']}" for c in context_chunks
    )

    system_prompt = (
        "You are a helpful AI assistant. Answer the user's question using ONLY the "
        "provided context below. If the answer is not in the context, say "
        "'I don't have that information in my knowledge base.' "
        "Always mention which document your answer comes from."
    )

    user_prompt = f"Context:\n{context_text}\n\nQuestion: {question}"

    manager = _get_manager()
    response = manager.complete(
        prompt=user_prompt,
        system=system_prompt,
    )
    return response
