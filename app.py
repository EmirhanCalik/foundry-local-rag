import streamlit as st
from src.database import chunk_count
from src.retrieval import find_relevant_chunks
from src.llm import generate_answer

st.set_page_config(
    page_title="Local RAG AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Cached resources (initialized ONCE, shared across all reruns) ────────────

@st.cache_resource(show_spinner=False)
def load_embedding_client():
    from src.foundry_client import get_embedding_client
    return get_embedding_client()


@st.cache_resource(show_spinner=False)
def load_chat_client():
    from src.foundry_client import get_chat_client
    return get_chat_client()


@st.cache_resource(show_spinner=False)
def init_knowledge_base():
    from src.ingest import ingest_documents
    emb = load_embedding_client()
    ingest_documents(emb_client=emb)
    return True

# ── Sidebar ──────────────────────────────────────────────────────────────────

with st.sidebar:
    st.title("🤖 RAG Assistant")
    st.caption("Microsoft Foundry Local")
    st.divider()

    st.subheader("📚 Knowledge Base")

    kb_ready = False
    try:
        with st.spinner("Loading embedding model..."):
            emb_client = load_embedding_client()
        with st.spinner("Initializing knowledge base..."):
            init_knowledge_base()
        kb_ready = True
        count = chunk_count()
        st.success(f"Ready — {count} chunks loaded")
    except Exception as e:
        st.error(f"Knowledge base error: {e}")

    if st.button("🔄 Re-ingest Documents", disabled=not kb_ready):
        with st.spinner("Re-ingesting all documents..."):
            from src.ingest import ingest_documents
            init_knowledge_base.clear()
            ingest_documents(emb_client=emb_client, force=True)
            init_knowledge_base()
        st.success("Done!")
        st.rerun()

    st.divider()
    st.subheader("🧠 Models")
    st.caption(f"Embedding: `qwen3-embedding-0.6b`")
    st.caption(f"Chat: `phi-3.5-mini`")

    st.divider()
    st.subheader("ℹ️ How it works")
    st.markdown("""
1. **Retrieve** — Your question is embedded and compared to all document chunks via cosine similarity
2. **Augment** — Top-3 matching chunks are added as context
3. **Generate** — Local LLM answers using only that context
    """)

# ── Main chat area ────────────────────────────────────────────────────────────

st.title("Local RAG AI Assistant")
st.caption("Powered by **Microsoft Foundry Local** · 100% offline · No cloud needed")

# Load chat client (cached)
chat_ready = False
try:
    with st.spinner("Loading chat model (first time may take a few minutes)..."):
        chat_client = load_chat_client()
    chat_ready = True
except Exception as e:
    st.error(f"Chat model error: {e}")
    st.stop()

if not kb_ready:
    st.warning("Knowledge base is not ready. Check the sidebar for errors.")
    st.stop()

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render existing chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("📄 Sources used"):
                for s in msg["sources"]:
                    score_pct = int(s["score"] * 100)
                    st.markdown(f"**{s['source']}** — relevance: `{score_pct}%`")
                    st.markdown(f"> {s['content'][:300]}...")

# Chat input
if question := st.chat_input("Ask a question about your documents..."):
    if not question.strip():
        st.stop()

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base and generating answer..."):
            chunks = find_relevant_chunks(emb_client, question, top_k=3)
            answer = generate_answer(chat_client, question, chunks)

        st.markdown(answer)

        if chunks:
            with st.expander("📄 Sources used"):
                for c in chunks:
                    score_pct = int(c["score"] * 100)
                    st.markdown(f"**{c['source']}** — relevance: `{score_pct}%`")
                    st.markdown(f"> {c['content'][:300]}...")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": chunks
    })
