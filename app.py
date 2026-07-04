import streamlit as st
from src.database import chunk_count
from src.retrieval import find_relevant_chunks
from src.llm import generate_answer, generate_chitchat_reply

st.set_page_config(
    page_title="RAG Chatbot | Foundry Local",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Cached resources ──────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_embedding_client():
    from src.foundry_client import get_embedding_client
    return get_embedding_client()

@st.cache_resource(show_spinner=False)
def load_chat_client():
    from src.foundry_client import get_chat_client
    return get_chat_client()

@st.cache_resource(show_spinner=False)
def load_chitchat_client():
    from src.foundry_client import get_chitchat_client
    return get_chitchat_client()

@st.cache_resource(show_spinner=False)
def init_knowledge_base():
    from src.ingest import ingest_documents
    emb = load_embedding_client()
    ingest_documents(emb_client=emb)
    return True

# ── Sidebar CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
.sb-header {
    background: linear-gradient(135deg, #0078d4 0%, #003d6b 100%);
    border-radius: 10px; padding: 16px 18px; color: white; margin-bottom: 16px;
}
.sb-header h3 { margin: 0 0 2px 0; font-size: 1.1rem; font-weight: 700; }
.sb-header p  { margin: 0; font-size: 0.78rem; opacity: 0.85; }
.sb-model-row {
    display: flex; align-items: center; gap: 8px;
    background: #f0f4f8; border-radius: 8px;
    padding: 8px 12px; margin: 5px 0; font-size: 0.83rem;
}
.sb-model-dot { width: 8px; height: 8px; border-radius: 50%;
    background: #107c10; flex-shrink: 0; }
.sb-step { display: flex; gap: 8px; margin: 5px 0; font-size: 0.82rem; color: #333; }
.sb-step-num {
    background: #0078d4; color: white; border-radius: 50%;
    width: 20px; height: 20px; min-width: 20px;
    text-align: center; line-height: 20px;
    font-size: 0.7rem; font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""<div class="sb-header">
        <h3>🤖 RAG Chatbot</h3>
        <p>Microsoft Foundry Local · 100% Offline</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("**📚 Knowledge Base**")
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

    if st.button("🔄 Re-ingest Documents", disabled=not kb_ready, use_container_width=True):
        with st.spinner("Re-ingesting all documents..."):
            from src.ingest import ingest_documents
            init_knowledge_base.clear()
            ingest_documents(emb_client=emb_client, force=True)
            init_knowledge_base()
        st.success("Done!")
        st.rerun()

    st.divider()
    st.markdown("**🧠 Models**")
    st.markdown("""
<div class="sb-model-row">
    <div class="sb-model-dot"></div>
    <div><b>Embedding</b><br><span style="color:#666;font-size:0.77rem">qwen3-embedding-0.6b</span></div>
</div>
<div class="sb-model-row">
    <div class="sb-model-dot"></div>
    <div><b>Chat</b><br><span style="color:#666;font-size:0.77rem">phi-3.5-mini (3.8B)</span></div>
</div>
<div class="sb-model-row">
    <div class="sb-model-dot"></div>
    <div><b>Chitchat</b><br><span style="color:#666;font-size:0.77rem">qwen2.5-0.5b</span></div>
</div>
""", unsafe_allow_html=True)

    st.divider()
    st.markdown("**ℹ️ How it works**")
    st.markdown("""
<div class="sb-step">
  <div class="sb-step-num">1</div>
  <div><b>Retrieve</b> — embed question → cosine search</div>
</div>
<div class="sb-step">
  <div class="sb-step-num">2</div>
  <div><b>Augment</b> — top-3 chunks added to prompt</div>
</div>
<div class="sb-step">
  <div class="sb-step-num">3</div>
  <div><b>Generate</b> — LLM answers using context only</div>
</div>
""", unsafe_allow_html=True)

    st.divider()
    st.caption("🏫 Microsoft Summer School 2026")

# ── Main chat area ────────────────────────────────────────────────────────────
st.title("🤖 Local RAG AI Assistant")
st.caption("Powered by **Microsoft Foundry Local** · 100% offline · No cloud needed")
st.markdown("---")

chat_ready = False
try:
    with st.spinner("Loading chat model (first time may take a few minutes)..."):
        chat_client = load_chat_client()
    chat_ready = True
except Exception as e:
    st.error(f"Chat model error: {e}")
    st.stop()

chitchat_client = None
try:
    with st.spinner("Loading chitchat model..."):
        chitchat_client = load_chitchat_client()
except Exception as e:
    st.sidebar.warning(f"Chitchat model unavailable: {e}. Casual messages will use the knowledge base.")

if not kb_ready:
    st.warning("Knowledge base is not ready. Check the sidebar for errors.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("📄 Sources used"):
                for s in msg["sources"]:
                    score_pct = int(s["score"] * 100)
                    st.markdown(f"**{s['source']}** — relevance: `{score_pct}%`")
                    st.markdown(f"> {s['content'][:300]}...")

if question := st.chat_input("Ask a question about your documents..."):
    if not question.strip():
        st.stop()

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        chunks = []
        reply = None
        if chitchat_client is not None:
            with st.spinner("Thinking..."):
                reply = generate_chitchat_reply(chitchat_client, question)

        if reply is not None:
            answer = reply
            st.markdown(answer)
        else:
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
