from src.ingest import ingest_documents
from src.retrieval import find_relevant_chunks
from src.llm import generate_answer


def answer_query(question: str) -> str:
    chunks = find_relevant_chunks(question, top_k=3)
    return generate_answer(question, chunks)


def main():
    print("=== Local RAG AI Assistant (Microsoft Foundry Local) ===")
    print("Ingesting documents into knowledge base...")
    ingest_documents()
    print("Ready! Type your question (or 'quit' to exit).\n")

    while True:
        question = input("You: ").strip()
        if not question:
            continue
        if question.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        answer = answer_query(question)
        print(f"\nAssistant: {answer}\n")


if __name__ == "__main__":
    main()
