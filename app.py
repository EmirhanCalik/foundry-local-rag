import streamlit as st
from src.ingest import ingest_documents, chunk_count
from src.retrieval import find_relevant_chunks
from src.llm import generate_answer

st.set_page_config(page_title="Local RAG Assistant", page_icon="🤖", layout="centered")
st.title("🤖 Local RAG AI Assistant")
st.caption("Powered by Microsoft Foundry Local — 100% offline, no cloud needed.")

# Initialize knowledge base on first run
if "db_ready" not in st.session_state:
    with st.spinner("Loading knowledge base..."):
        ingest_documents()
    st.session_state.db_ready = True
    st.session_state.messages = []

# Show chunk count in sidebar
with st.sidebar:
    st.header("Knowledge Base")
    count = chunk_count()
    st.metric("Document Chunks", count)
    if st.button("Re-ingest Documents"):
        with st.spinner("Re-ingesting..."):
            ingest_documents(force=True)
        st.success("Done!")
        st.rerun()

# Chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources"):
                for s in msg["sources"]:
                    st.markdown(f"**{s['source']}** (score: {s['score']:.3f})\n\n> {s['content'][:200]}...")

# Chat input
if question := st.chat_input("Ask a question about your documents..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            chunks = find_relevant_chunks(question, top_k=3)
            answer = generate_answer(question, chunks)
        st.markdown(answer)
        if chunks:
            with st.expander("Sources used"):
                for c in chunks:
                    st.markdown(f"**{c['source']}** (similarity: {c['score']:.3f})\n\n> {c['content'][:200]}...")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": chunks
    })
