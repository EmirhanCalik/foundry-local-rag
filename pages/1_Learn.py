"""Hafta 1 ve 2 interaktif ogrenme modulu / Week 1 & 2 interactive learning module"""
import streamlit as st

st.set_page_config(page_title="Learn | RAG Assistant", page_icon="📖", layout="wide")

# ── Dil secimi / Language selection ─────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

col1, col2 = st.columns([8, 2])
with col1:
    st.title("📖 Öğren / Learn")
with col2:
    btn_label = "🇬🇧 Switch to EN" if st.session_state["lang"] == "TR" else "🇹🇷 TR'ye geç"
    if st.button(btn_label):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

# ── Sekmeler / Tabs ─────────────────────────────────────────────────────────
week1_tab, week2_tab = st.tabs([
    "📅 Hafta 1 — RAG & Foundry Local" if TR else "📅 Week 1 — RAG & Foundry Local",
    "📅 Hafta 2 — Embedding & SQLite"   if TR else "📅 Week 2 — Embedding & SQLite",
])

# ════════════════════════════════════════════════════════════════════════════
# HAFTA 1 / WEEK 1
# ════════════════════════════════════════════════════════════════════════════
with week1_tab:
    st.header("RAG ve Foundry Local" if TR else "RAG & Foundry Local")

    # ── Konu 1: RAG ─────────────────────────────────────────────────────────
    with st.expander("🔍 RAG Nedir? / What is RAG?" if TR else "🔍 What is RAG?", expanded=True):
        if TR:
            st.markdown("""
**RAG (Retrieval-Augmented Generation)**, bir yapay zeka tasarım desenidir.
LLM'ler mükemmel değildir — sorduğun şeyi bilmeyebilir veya yanlış cevap verebilir (**hallucination**).

RAG bu sorunu 3 adımda çözer:

1. **Retrieve (Getir)** → Soruyla alakalı belgeleri vektör aramasıyla bul
2. **Augment (Zenginleştir)** → Bulunan belgeleri soruyla birleştir
3. **Generate (Üret)** → LLM bu bağlamı kullanarak doğru ve kaynaklı cevap üretir
            """)
        else:
            st.markdown("""
**RAG (Retrieval-Augmented Generation)** is an AI design pattern.
LLMs aren't perfect — they may not know what you ask or give wrong answers (**hallucination**).

RAG solves this in 3 steps:

1. **Retrieve** → Find relevant documents via vector search
2. **Augment** → Combine found documents with the question
3. **Generate** → LLM uses this context to produce accurate, sourced answers
            """)

        st.code("""
# RAG akışı / RAG flow (gerçek projemizden / from our real project)

# 1. Embedding ile arama / Search with embedding
chunks = find_relevant_chunks(emb_client, query, top_k=3)

# 2. LLM'den cevap al / Get answer from LLM (bağlam otomatik eklenir)
answer = generate_answer(chat_client, query, chunks)
        """, language="python")

        st.info("🧪 Egzersiz / Exercise: `exercises/week1/02_rag_roleplay.py` — RAG'ı elle simüle et!")

    # ── Konu 2: Foundry Local ────────────────────────────────────────────────
    with st.expander("🖥️ Microsoft Foundry Local"):
        col_a, col_b = st.columns(2)
        with col_a:
            if TR:
                st.markdown("**✅ Avantajlar**")
                st.markdown("- İnternet gerekmez (çıkarım için)\n- GPU zorunlu değil\n- Veri gizliliği\n- Ücretsiz")
            else:
                st.markdown("**✅ Advantages**")
                st.markdown("- No internet needed (for inference)\n- No GPU required\n- Data privacy\n- Free")
        with col_b:
            if TR:
                st.markdown("**⚠️ Dezavantajlar**")
                st.markdown("- İlk indirme gerektirir (~3 GB)\n- Bulut modellerinden yavaş\n- Sınırlı model seçeneği")
            else:
                st.markdown("**⚠️ Disadvantages**")
                st.markdown("- Initial download required (~3 GB)\n- Slower than cloud models\n- Limited model options")

        st.code("""
from foundry_local_sdk import FoundryLocalManager, Configuration

config = Configuration(app_name="my-app")
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

model = manager.catalog.get_model("phi-3.5-mini")
model.download()   # ilk kez indirir / downloads first time
model.load()       # RAM'e yükler / loads to RAM
client = model.get_chat_client()
        """, language="python")

        st.info("🧪 Egzersiz / Exercise: `exercises/week1/01_hello_foundry.py`")

    # ── Konu 3: Proje Yapısı ────────────────────────────────────────────────
    with st.expander("🐍 Python Proje Yapısı / Project Structure" if TR else "🐍 Python Project Structure"):
        st.code("""
foundry-local-rag/
├── app.py              # Streamlit web arayüzü / web UI
├── main.py             # CLI giriş noktası / CLI entry
├── src/
│   ├── database.py     # SQLite işlemleri / SQLite ops
│   ├── ingest.py       # Belge yükleme / Document ingestion
│   ├── retrieval.py    # Vektör arama / Vector search
│   ├── llm.py          # LLM entegrasyonu / LLM integration
│   └── foundry_client.py  # SDK sarmalayıcı / SDK wrapper
├── exercises/          # Öğrenci egzersizleri / Student exercises
└── handbook/           # El kitabı / Student handbook
        """, language="text")

        if TR:
            st.markdown("""
**Neden `src/` klasörü?**
Her dosya tek bir iş yapar. Bu _tek sorumluluk ilkesi_ kod okunabilirliğini artırır.
`database.py` değiştiğinde `retrieval.py` etkilenmez.
            """)
        else:
            st.markdown("""
**Why the `src/` folder?**
Each file does one job. This _single responsibility principle_ improves readability.
When `database.py` changes, `retrieval.py` is not affected.
            """)

        st.info("🧪 Egzersiz / Exercise: `exercises/week1/03_project_structure.py`")

    st.divider()
    with st.expander("📋 Hafta 1 Kontrol Listesi / Week 1 Checklist" if TR else "📋 Week 1 Checklist"):
        st.checkbox("Foundry Local kuruldu / installed")
        st.checkbox("`01_hello_foundry.py` çalıştırıldı / run")
        st.checkbox("RAG roleplay egzersizi tamamlandı / done")
        st.checkbox("RAG'ın 3 adımını açıklayabiliyorum / I can explain")
        st.checkbox("Proje yapısı incelendi / explored")

# ════════════════════════════════════════════════════════════════════════════
# HAFTA 2 / WEEK 2
# ════════════════════════════════════════════════════════════════════════════
with week2_tab:
    st.header("Embedding, Cosine Similarity, SQLite, Prompt Engineering")

    # ── Konu 1: Embedding ───────────────────────────────────────────────────
    with st.expander("🧮 Embedding Nedir? / What is an Embedding?", expanded=True):
        if TR:
            st.markdown("""
**Embedding**, metni sayısal bir vektöre dönüştürür.
Anlamca benzer metinler → birbirine **yakın** vektörler üretir.
Bu sayede bilgisayar "anlam benzerliğini" ölçebilir.
            """)
        else:
            st.markdown("""
**Embedding** converts text into a numerical vector.
Semantically similar texts → **nearby** vectors.
This allows computers to measure "semantic similarity."
            """)

        col_a, col_b = st.columns(2)
        with col_a:
            st.code('"Python programlama dilidir"\n→ [0.82, 0.11, 0.34, ...]', language="text")
        with col_b:
            st.code('"Python is a programming language"\n→ [0.79, 0.13, 0.31, ...]', language="text")

        st.success("✓ " + ("Bu iki vektör birbirine çok yakın → Cosine Similarity ≈ 0.98" if TR
                           else "These two vectors are very close → Cosine Similarity ≈ 0.98"))
        st.info("🧪 `exercises/week2/01_embedding_demo.py`")

    # ── Konu 2: Cosine Similarity ───────────────────────────────────────────
    with st.expander("📐 Cosine Similarity"):
        st.latex(r"\cos(\theta) = \frac{A \cdot B}{|A| \times |B|}")

        col_a, col_b = st.columns(2)
        with col_a:
            if TR:
                st.markdown("""
| Değer | Anlam |
|-------|-------|
| 1.0 | Tamamen aynı anlam |
| 0.9+ | Çok benzer |
| 0.7+ | Benzer |
| 0.5- | Alakasız |
| 0.0 | Hiç ilgisi yok |
                """)
            else:
                st.markdown("""
| Value | Meaning |
|-------|---------|
| 1.0 | Exactly same meaning |
| 0.9+ | Very similar |
| 0.7+ | Similar |
| 0.5- | Unrelated |
| 0.0 | No relation |
                """)
        with col_b:
            st.code("""
# Formülü Python'da / Formula in Python
import math

def cosine_similarity(a, b):
    dot = sum(x*y for x,y in zip(a,b))
    mag_a = math.sqrt(sum(x**2 for x in a))
    mag_b = math.sqrt(sum(x**2 for x in b))
    return dot / (mag_a * mag_b)
            """, language="python")

        st.info("🧪 `exercises/week2/02_cosine_similarity.py`")

    # ── Konu 3: SQLite ──────────────────────────────────────────────────────
    with st.expander("🗄️ SQLite"):
        if TR:
            st.markdown("""
SQLite, sunucu gerektirmeyen dosya tabanlı bir veritabanıdır.
Python'a dahildir — pip install gerekmez.
Tek bir `.db` dosyasında hem metin hem embedding vektörlerini saklarız.
            """)
        else:
            st.markdown("""
SQLite is a serverless, file-based database.
It's built into Python — no pip install needed.
We store both text and embedding vectors in a single `.db` file.
            """)

        st.code("""
import sqlite3, json

conn = sqlite3.connect("knowledge_base.db")

# Oluştur / Create
conn.execute(\"\"\"
    CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY,
        source TEXT, content TEXT, embedding TEXT
    )
\"\"\")

# Ekle / Insert
conn.execute("INSERT INTO documents VALUES (?,?,?,?)",
    (None, "file.txt", "content here", json.dumps([0.8, 0.2])))

# Sorgula / Query
rows = conn.execute("SELECT * FROM documents").fetchall()
        """, language="python")

        st.info("🧪 `exercises/week2/03_sqlite_sandbox.py`")

    # ── Konu 4: Prompt Engineering ──────────────────────────────────────────
    with st.expander("✍️ Prompt Engineering"):
        if TR:
            st.markdown("""
**System prompt:** Modele rolünü söyler — nasıl davranacağını belirler.
**User prompt:** Kullanıcının gerçek sorusunu içerir.
            """)
        else:
            st.markdown("""
**System prompt:** Tells the model its role — defines how it should behave.
**User prompt:** Contains the user's actual question.
            """)

        st.code("""
messages = [
    {
        "role": "system",
        "content": (
            "Sen yardimci bir AI'sin. "
            "Cevabi SADECE verilen baglamdan ver. "
            "Bilmiyorsan 'Bilmiyorum' de."
        )
    },
    {
        "role": "user",
        "content": f"Bagiam:\\n{context}\\n\\nSoru: {question}"
    }
]
response = client.complete_chat(messages)
        """, language="python")

        st.info("🧪 `exercises/week2/04_prompt_engineering.py`")

    st.divider()
    with st.expander("📋 Hafta 2 Kontrol Listesi / Week 2 Checklist" if TR else "📋 Week 2 Checklist"):
        st.checkbox("Embedding demo çalıştırıldı / run")
        st.checkbox("Cosine similarity formülünü elle hesapladım / calculated manually")
        st.checkbox("SQLite sandbox tamamlandı / done")
        st.checkbox("3 farklı prompt denendi / tried")
        st.checkbox("RAG'da embedding'in rolünü açıklayabiliyorum / I can explain")
