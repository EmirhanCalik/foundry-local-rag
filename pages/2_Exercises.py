"""Exercise scriptlerini tarayicidan calistir / Run exercise scripts from the browser"""
import streamlit as st
import subprocess
import sys
import os

st.set_page_config(page_title="Exercises | RAG Assistant", page_icon="🔬", layout="wide")

if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

col1, col2 = st.columns([8, 2])
with col1:
    st.title("🔬 Egzersizler / Exercises")
with col2:
    btn_label = "🇬🇧 Switch to EN" if st.session_state["lang"] == "TR" else "🇹🇷 TR'ye geç"
    if st.button(btn_label):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

PYTHON = sys.executable
BASE = os.path.dirname(os.path.dirname(__file__))

EXERCISES = [
    {
        "week": "📅 Hafta 1 / Week 1" if TR else "📅 Week 1",
        "items": [
            {
                "title": "01 — Hello Foundry Local",
                "file": "exercises/week1/01_hello_foundry.py",
                "desc": "Foundry Local SDK ile ilk LLM bağlantısı." if TR else "First LLM connection with Foundry Local SDK.",
                "timeout": 120,
                "needs_foundry": True,
            },
            {
                "title": "02 — RAG Roleplay",
                "file": "exercises/week1/02_rag_roleplay.py",
                "desc": "RAG akışını LLM olmadan elle simüle et." if TR else "Simulate RAG flow manually without LLM.",
                "timeout": 10,
                "needs_foundry": False,
                "stdin": "RAG helps reduce hallucination by grounding answers in documents.\n"
            },
            {
                "title": "03 — Project Structure",
                "file": "exercises/week1/03_project_structure.py",
                "desc": "Python proje yapısını ve modül sistemini incele." if TR else "Explore Python project structure and module system.",
                "timeout": 15,
                "needs_foundry": False,
            },
        ]
    },
    {
        "week": "📅 Hafta 2 / Week 2" if TR else "📅 Week 2",
        "items": [
            {
                "title": "01 — Embedding Demo",
                "file": "exercises/week2/01_embedding_demo.py",
                "desc": "5 cümleyi embed et ve benzerlik matrisini gör." if TR else "Embed 5 sentences and see the similarity matrix.",
                "timeout": 180,
                "needs_foundry": True,
            },
            {
                "title": "02 — Cosine Similarity",
                "file": "exercises/week2/02_cosine_similarity.py",
                "desc": "Cosine similarity formülünü adım adım uygula." if TR else "Apply cosine similarity formula step by step.",
                "timeout": 15,
                "needs_foundry": False,
            },
            {
                "title": "03 — SQLite Sandbox",
                "file": "exercises/week2/03_sqlite_sandbox.py",
                "desc": "Veritabanı oluştur, veri ekle ve sorgula." if TR else "Create a database, insert data and query it.",
                "timeout": 15,
                "needs_foundry": False,
            },
            {
                "title": "04 — Prompt Engineering",
                "file": "exercises/week2/04_prompt_engineering.py",
                "desc": "Aynı soruya 3 farklı prompt stratejisi dene." if TR else "Try 3 different prompt strategies for the same question.",
                "timeout": 240,
                "needs_foundry": True,
            },
        ]
    }
]


def run_script(script_path: str, timeout: int, stdin_input: str = "") -> tuple:
    full_path = os.path.join(BASE, script_path)
    if not os.path.exists(full_path):
        return f"Dosya bulunamadi / File not found: {script_path}", False
    try:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        result = subprocess.run(
            [PYTHON, full_path],
            capture_output=True, text=True,
            timeout=timeout, cwd=BASE,
            input=stdin_input or "",
            encoding="utf-8",
            env=env,
        )
        output = result.stdout or ""
        if result.stderr:
            output += f"\n[STDERR]:\n{result.stderr}"
        return output, result.returncode == 0
    except subprocess.TimeoutExpired:
        return f"Zaman asimi / Timeout ({timeout}s) — Bu script uzun surer, terminalde calistir.", False
    except Exception as e:
        return f"Hata / Error: {e}", False


for week_data in EXERCISES:
    st.header(week_data["week"])
    for ex in week_data["items"]:
        with st.expander(f"📄 {ex['title']}"):
            st.caption(ex["desc"])

            if ex["needs_foundry"]:
                st.info("⚡ " + (
                    "Bu egzersiz Foundry Local modellerini kullanır — ilk çalıştırmada yavaş olabilir (model yükleniyor)."
                    if TR else
                    "This exercise uses Foundry Local models — may be slow on first run (model loading)."
                ))

            col_a, col_b = st.columns([1, 3])
            with col_a:
                run_btn = st.button(
                    "▶ Çalıştır" if TR else "▶ Run",
                    key=f"run_{ex['file']}"
                )
            with col_b:
                show_code = st.toggle(
                    "Kodu göster / Show code" if TR else "Show code",
                    key=f"code_{ex['file']}"
                )

            if show_code:
                full = os.path.join(BASE, ex["file"])
                if os.path.exists(full):
                    with open(full, "r", encoding="utf-8") as f:
                        st.code(f.read(), language="python")
                else:
                    st.warning(f"Dosya bulunamadı: {ex['file']}")

            if run_btn:
                spinner_msg = f"Çalışıyor: {ex['title']}..." if TR else f"Running: {ex['title']}..."
                with st.spinner(spinner_msg):
                    stdin = ex.get("stdin", "")
                    output, success = run_script(ex["file"], ex["timeout"], stdin)

                if success:
                    st.success("✅ " + ("Tamamlandı!" if TR else "Complete!"))
                else:
                    st.error("❌ " + ("Hata oluştu." if TR else "Error occurred."))

                st.code(output or "(Çıktı yok / No output)", language="text")

st.divider()
if TR:
    st.caption("💡 İpucu: Foundry gerektiren scriptler uzun sürebilir. İlk kez çalıştırıyorsan RAG Chatbot sayfasından modeli önce yükle.")
else:
    st.caption("💡 Tip: Scripts that need Foundry may take a while. For first run, load the models from the RAG Chatbot page first.")
