import numpy as np
from foundry_local import FoundryLocalManager
from src.database import get_all_chunks
from src.ingest import EMBEDDING_MODEL

_embedding_manager: FoundryLocalManager | None = None


def _get_manager() -> FoundryLocalManager:
    global _embedding_manager
    if _embedding_manager is None:
        _embedding_manager = FoundryLocalManager(EMBEDDING_MODEL)
    return _embedding_manager


def cosine_similarity(a: list[float], b: list[float]) -> float:
    va = np.array(a, dtype=np.float32)
    vb = np.array(b, dtype=np.float32)
    norm_a = np.linalg.norm(va)
    norm_b = np.linalg.norm(vb)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return float(np.dot(va, vb) / (norm_a * norm_b))


def find_relevant_chunks(query: str, top_k: int = 3) -> list[dict]:
    manager = _get_manager()
    query_embedding = manager.embed([query])[0]

    all_chunks = get_all_chunks()
    if not all_chunks:
        return []

    scored = []
    for chunk in all_chunks:
        score = cosine_similarity(query_embedding, chunk["embedding"])
        scored.append({**chunk, "score": score})

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]
