import os
from foundry_local import FoundryLocalManager
from src.database import init_db, insert_chunk, clear_db, chunk_count

DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "docs")
EMBEDDING_MODEL = "qwen3-embedding-0.6b"
CHUNK_SIZE = 300  # approximate characters per chunk


def read_documents(docs_dir: str = DOCS_DIR) -> list[dict]:
    docs = []
    for filename in os.listdir(docs_dir):
        if filename.endswith(".txt"):
            path = os.path.join(docs_dir, filename)
            with open(path, "r", encoding="utf-8") as f:
                docs.append({"source": filename, "content": f.read()})
    return docs


def split_into_chunks(text: str, chunk_size: int = CHUNK_SIZE) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []
    current = ""
    for para in paragraphs:
        if len(current) + len(para) < chunk_size:
            current = (current + "\n\n" + para).strip()
        else:
            if current:
                chunks.append(current)
            current = para
    if current:
        chunks.append(current)
    return chunks


def ingest_documents(force: bool = False):
    init_db()
    if chunk_count() > 0 and not force:
        print(f"[Ingest] Database already has {chunk_count()} chunks. Skipping. Use force=True to re-ingest.")
        return

    if force:
        clear_db()
        print("[Ingest] Cleared existing database.")

    manager = FoundryLocalManager(EMBEDDING_MODEL)
    print(f"[Ingest] Loaded embedding model: {EMBEDDING_MODEL}")

    docs = read_documents()
    total_chunks = 0

    for doc in docs:
        chunks = split_into_chunks(doc["content"])
        print(f"[Ingest] Processing '{doc['source']}' -> {len(chunks)} chunks")
        for i, chunk in enumerate(chunks):
            embedding = manager.embed([chunk])[0]
            insert_chunk(doc["source"], i, chunk, embedding)
            total_chunks += 1

    print(f"[Ingest] Done. Inserted {total_chunks} chunks into database.")


if __name__ == "__main__":
    ingest_documents(force=True)
