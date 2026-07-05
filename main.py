from src.foundry_client import get_embedding_client, get_chat_client, get_chitchat_client
from src.ingest import ingest_documents
from src.retrieval import find_relevant_chunks
from src.llm import generate_answer, generate_chitchat_reply


def main():
    print("=== Local RAG AI Assistant (Microsoft Foundry Local) ===")

    print("Loading models...")
    emb_client = get_embedding_client()
    chat_client = get_chat_client()

    try:
        chitchat_client = get_chitchat_client()
    except Exception as e:
        print(f"Chitchat model unavailable ({e}); casual messages will use the knowledge base instead.")
        chitchat_client = None

    print("Ingesting documents into knowledge base...")
    ingest_documents(emb_client=emb_client)
    print("Ready! Type your question (or 'quit' to exit).\n")

    while True:
        question = input("You: ").strip()
        if not question:
            continue
        if question.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        reply = None
        if chitchat_client is not None:
            reply = generate_chitchat_reply(chitchat_client, question)

        if reply is not None:
            print(f"\nAssistant: {reply}\n")
        else:
            chunks = find_relevant_chunks(emb_client, question, top_k=5)
            answer = generate_answer(chat_client, question, chunks)
            print(f"\nAssistant: {answer}\n")
            if chunks:
                print("Sources:", ", ".join(c["source"] for c in chunks))
                print()


if __name__ == "__main__":
    main()
