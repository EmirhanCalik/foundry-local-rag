import numpy as np
from src.database import get_all_chunks


def cosine_similarity(a: list[float], b: list[float]) -> float:
    va, vb = np.array(a, dtype=np.float32), np.array(b, dtype=np.float32)
    na, nb = np.linalg.norm(va), np.linalg.norm(vb)
    if na == 0 or nb == 0:
        return 0.0
    return float(np.dot(va, vb) / (na * nb))


def find_relevant_chunks(emb_client, query: str, top_k: int = 3) -> list[dict]:
    resp = emb_client.generate_embedding(query)
    query_vec = resp.data[0].embedding

    chunks = get_all_chunks()
    if not chunks:
        return []

    scored = sorted(
        [{**c, "score": cosine_similarity(query_vec, c["embedding"])} for c in chunks],
        key=lambda x: x["score"],
        reverse=True
    )
    return scored[:top_k]
