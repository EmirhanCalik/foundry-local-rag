# Phase 1 Learning Platform Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a complete Phase 1 foundational learning platform — 7 exercise scripts, 3 Streamlit pages, bilingual student handbook, and quiz system — on top of the existing RAG chatbot.

**Architecture:** Standalone Python scripts in `exercises/` teach concepts interactively via terminal. Three new Streamlit pages in `pages/` provide a browser-based learning experience with TR/EN toggle. Markdown files in `handbook/` and `tests/` serve as student reference and assessment material.

**Tech Stack:** Python 3.11, Streamlit 1.58, foundry-local-sdk 1.2.3, sqlite3 (stdlib), numpy, subprocess (stdlib)

## Global Constraints

- All exercise scripts must run standalone: `python exercises/week1/01_hello_foundry.py`
- Turkish comments in every Python file, English for variable/function names
- TR/EN toggle stored in `st.session_state["lang"]`, default `"TR"`
- Streamlit pages use `pages/` directory (auto-discovered by Streamlit)
- No new pip packages — only stdlib + already-installed packages
- Every script ends with a `# GÖREV / TASK` section for students to extend
- Venv path: `venv/Scripts/python.exe` (Windows)

---

## File Map

**Create:**
- `exercises/__init__.py`
- `exercises/week1/01_hello_foundry.py`
- `exercises/week1/02_rag_roleplay.py`
- `exercises/week1/03_project_structure.py`
- `exercises/week2/01_embedding_demo.py`
- `exercises/week2/02_cosine_similarity.py`
- `exercises/week2/03_sqlite_sandbox.py`
- `exercises/week2/04_prompt_engineering.py`
- `pages/1_📖_Learn.py`
- `pages/2_🔬_Exercises.py`
- `pages/3_📊_Quiz.py`
- `handbook/week1_rag_foundations.md`
- `handbook/week2_embeddings_sqlite.md`
- `handbook/glossary.md`
- `tests/week1_quiz.md`
- `tests/week2_quiz.md`
- `tests/answers/week1_answers.md`
- `tests/answers/week2_answers.md`

**Modify:**
- `README.md` — Phase 1 materials section ekle

---

### Task 1: Directory Scaffolding

**Files:**
- Create: `exercises/__init__.py`, `exercises/week1/__init__.py`, `exercises/week2/__init__.py`
- Create: `pages/.gitkeep`, `handbook/.gitkeep`, `tests/answers/.gitkeep`

- [ ] **Step 1: Dizinleri oluştur**

```powershell
cd "C:\Users\Emirhan Çalık\Desktop\Azure Foundry Local LLM(Microsoft)"
New-Item -ItemType Directory -Force exercises/week1
New-Item -ItemType Directory -Force exercises/week2
New-Item -ItemType Directory -Force pages
New-Item -ItemType Directory -Force handbook
New-Item -ItemType Directory -Force tests/answers
"" | Out-File exercises/__init__.py
"" | Out-File exercises/week1/__init__.py
"" | Out-File exercises/week2/__init__.py
```

- [ ] **Step 2: Commit**

```powershell
git add exercises/ pages/ handbook/ tests/
git commit -m "scaffold: add Phase 1 directory structure"
```

---

### Task 2: Week 1 — Exercise 1 (Hello Foundry)

**Files:**
- Create: `exercises/week1/01_hello_foundry.py`

**Produces:** `run_hello_foundry()` — çalıştırılabilir script, LLM'den cevap döner

- [ ] **Step 1: Dosyayı yaz**

```python
# exercises/week1/01_hello_foundry.py
"""
HAFTA 1 - EGZERSİZ 1: Foundry Local'e Merhaba!
WEEK 1  - EXERCISE 1: Hello Foundry Local!

Bu script Microsoft Foundry Local SDK'yı kullanarak
yerel bir LLM ile ilk bağlantını kurar.

This script uses Microsoft Foundry Local SDK to
make your first connection with a local LLM.
"""

from foundry_local_sdk import FoundryLocalManager, Configuration

# ── Türkçe Açıklama ─────────────────────────────────────────────────────────
# Configuration: SDK'ya uygulama adımızı söylüyoruz.
# Foundry Local bu ismi model önbellek klasörü için kullanır.
# ── English Explanation ──────────────────────────────────────────────────────
# Configuration: We tell the SDK our application name.
# Foundry Local uses this as the model cache folder name.

MODEL = "phi-3.5-mini"


def run_hello_foundry():
    print("=" * 60)
    print("  HAFTA 1 / WEEK 1 — Hello Foundry Local!")
    print("=" * 60)

    # SDK'yı başlat / Initialize the SDK
    print("\n[1/4] SDK başlatılıyor / Initializing SDK...")
    config = Configuration(app_name="foundry-rag")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    print("      ✓ SDK hazır / SDK ready")

    # Modeli yükle / Load the model
    print(f"\n[2/4] Model yükleniyor: {MODEL}")
    print("      (İlk kez indirme gerekebilir / First run may download)")
    model = manager.catalog.get_model(MODEL)
    model.download()
    model.load()
    print(f"      ✓ {MODEL} yüklendi / loaded")

    # Sohbet istemcisi oluştur / Create chat client
    print("\n[3/4] Sohbet istemcisi oluşturuluyor / Creating chat client...")
    client = model.get_chat_client()
    print("      ✓ İstemci hazır / Client ready")

    # İlk soruyu sor / Ask the first question
    prompt = "Merhaba! Kendini tek cümleyle tanıt. / Hello! Introduce yourself in one sentence."
    print(f"\n[4/4] Soru soruluyor / Asking question:")
    print(f"      >> {prompt}")
    print()

    messages = [{"role": "user", "content": prompt}]
    response = client.complete_chat(messages)
    answer = response.choices[0].message.content

    print("─" * 60)
    print("MODEL CEVABI / MODEL ANSWER:")
    print(answer)
    print("─" * 60)

    print("\n✅ Tebrikler! İlk yerel LLM çağrısını yaptın.")
    print("✅ Congratulations! You made your first local LLM call.")


# ── GÖREV / TASK ─────────────────────────────────────────────────────────────
# TR: Aşağıdaki soruyu kendi sorunla değiştir ve tekrar çalıştır.
#     Model ne zaman iyi cevap veriyor, ne zaman yanlış?
# EN: Replace the prompt below with your own question and re-run.
#     When does the model give good answers, when does it fail?
# ─────────────────────────────────────────────────────────────────────────────
MY_QUESTION = "What is the capital of Turkey?"  # <-- DEĞİŞTİR / CHANGE THIS


if __name__ == "__main__":
    run_hello_foundry()
    print("\n--- GÖREV / TASK ---")
    print(f"Sorum / My question: {MY_QUESTION}")
    # Buraya kendi çağrını yaz / Write your own call here
```

- [ ] **Step 2: Test et (çalışıyor mu?)**

```powershell
cd "C:\Users\Emirhan Çalık\Desktop\Azure Foundry Local LLM(Microsoft)"
.\venv\Scripts\python.exe exercises/week1/01_hello_foundry.py
```

Beklenen çıktı: `✅ Tebrikler! İlk yerel LLM çağrısını yaptın.`

- [ ] **Step 3: Commit**

```powershell
git add exercises/week1/01_hello_foundry.py
git commit -m "exercise: week1/01 hello foundry local"
```

---

### Task 3: Week 1 — Exercise 2 (RAG Roleplay)

**Files:**
- Create: `exercises/week1/02_rag_roleplay.py`

**Produces:** RAG'ı internet/LLM olmadan elle simüle eden interaktif script

- [ ] **Step 1: Dosyayı yaz**

```python
# exercises/week1/02_rag_roleplay.py
"""
HAFTA 1 - EGZERSİZ 2: RAG'ı Elle Simüle Et
WEEK 1  - EXERCISE 2: Simulate RAG Manually

RAG = Retrieve → Augment → Generate
Bu egzersizde LLM olmadan RAG'ın 3 adımını elle yapıyoruz.
In this exercise we perform RAG's 3 steps manually without an LLM.
"""

# ── Bilgi tabanımız / Our knowledge base ────────────────────────────────────
# Gerçek projede bunlar SQLite'tan gelir.
# In the real project these come from SQLite.
KNOWLEDGE_BASE = [
    {
        "id": 1,
        "source": "python_basics.txt",
        "content": "Python is a high-level, interpreted programming language known for its simplicity."
    },
    {
        "id": 2,
        "source": "rag_explained.txt",
        "content": "RAG stands for Retrieval-Augmented Generation. It retrieves relevant documents before generating answers."
    },
    {
        "id": 3,
        "source": "foundry_local_guide.txt",
        "content": "Foundry Local allows running LLMs completely offline on your device without any cloud account."
    },
    {
        "id": 4,
        "source": "python_basics.txt",
        "content": "Python supports integers, floats, strings, booleans, lists, and dictionaries as data types."
    },
    {
        "id": 5,
        "source": "rag_explained.txt",
        "content": "The main benefit of RAG is reduced hallucination because answers are grounded in real documents."
    },
]


def step1_retrieve(query: str, top_k: int = 2) -> list[dict]:
    """
    ADIM 1: GERİ AL (RETRIEVE)
    STEP 1: RETRIEVE

    TR: Sorgudaki anahtar kelimelere göre en alakalı belgeleri bul.
        Gerçek RAG'da bu cosine similarity ile yapılır (Hafta 2'de göreceksin).
        Şimdilik basit anahtar kelime eşleştirmesi kullanıyoruz.

    EN: Find the most relevant documents based on keywords in the query.
        Real RAG does this with cosine similarity (you'll see this in Week 2).
        For now we use simple keyword matching.
    """
    query_words = set(query.lower().split())
    scored = []
    for doc in KNOWLEDGE_BASE:
        doc_words = set(doc["content"].lower().split())
        # Kesişim skoru / Intersection score
        score = len(query_words & doc_words)
        scored.append({**doc, "score": score})

    # En yüksek skorlu belgeleri döndür / Return highest scored docs
    scored.sort(key=lambda x: x["score"], reverse=True)
    return [d for d in scored if d["score"] > 0][:top_k]


def step2_augment(query: str, retrieved_docs: list[dict]) -> str:
    """
    ADIM 2: ZENGINLEŞTIR (AUGMENT)
    STEP 2: AUGMENT

    TR: Alınan belgeleri kullanıcı sorusuyla birleştirerek
        LLM'e gönderilecek prompt'u oluştur.

    EN: Combine retrieved documents with the user query to
        build the prompt that will be sent to the LLM.
    """
    context = "\n\n".join(
        f"[Kaynak/Source: {d['source']}]\n{d['content']}"
        for d in retrieved_docs
    )
    prompt = (
        f"Aşağıdaki bağlamı kullanarak soruyu yanıtla.\n"
        f"Answer the question using only the context below.\n\n"
        f"BAĞLAM / CONTEXT:\n{context}\n\n"
        f"SORU / QUESTION: {query}"
    )
    return prompt


def step3_generate(prompt: str) -> str:
    """
    ADIM 3: ÜRET (GENERATE)
    STEP 3: GENERATE

    TR: Gerçekte bu adım Foundry Local LLM tarafından yapılır.
        Şimdilik biz "LLM" rolünü oynuyoruz — prompt'u okuyup cevap veriyoruz.

    EN: In reality this step is done by the Foundry Local LLM.
        For now WE play the "LLM" role — we read the prompt and answer it.
    """
    print("\n" + "═" * 60)
    print("  👤 SEN / YOU = LLM ROLÜNDE / PLAYING LLM ROLE")
    print("═" * 60)
    print("\nBu prompt LLM'e gönderilecek / This prompt would be sent to LLM:")
    print("─" * 60)
    print(prompt)
    print("─" * 60)
    answer = input("\nLLM olarak cevabını yaz / Write your answer as the LLM:\n> ")
    return answer


def simulate_rag(query: str):
    print("\n" + "█" * 60)
    print(f"  SORU / QUERY: {query}")
    print("█" * 60)

    # Adım 1 / Step 1
    print("\n📥 ADIM 1 / STEP 1: RETRIEVE")
    docs = step1_retrieve(query)
    if not docs:
        print("  ⚠ Alakalı belge bulunamadı / No relevant documents found")
        return
    for d in docs:
        print(f"  ✓ [{d['score']} eşleşme/match] {d['source']}: {d['content'][:60]}...")

    # Adım 2 / Step 2
    print("\n✍ ADIM 2 / STEP 2: AUGMENT")
    prompt = step2_augment(query, docs)
    print("  ✓ Prompt oluşturuldu / Prompt built")

    # Adım 3 / Step 3
    print("\n🤖 ADIM 3 / STEP 3: GENERATE")
    answer = step3_generate(prompt)

    print("\n" + "═" * 60)
    print("  📊 ÖZET / SUMMARY")
    print("═" * 60)
    print(f"  Soru / Query    : {query}")
    print(f"  Kaynaklar / Src : {[d['source'] for d in docs]}")
    print(f"  Cevap / Answer  : {answer}")


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 1 / WEEK 1 — RAG Simülasyonu / RAG Simulation")
    print("=" * 60)
    print("\nBu egzersizde SEN LLM rolünü oynayacaksın!")
    print("In this exercise YOU will play the role of the LLM!\n")

    sorular = [
        "What is RAG?",
        "How does Foundry Local work offline?",
    ]
    for soru in sorular:
        simulate_rag(soru)
        print()

    # ── GÖREV / TASK ─────────────────────────────────────────────────────────
    # TR: KNOWLEDGE_BASE listesine kendi dokümanını ekle ve yeni bir soru sor.
    # EN: Add your own document to KNOWLEDGE_BASE and ask a new question.
```

- [ ] **Step 2: Test et**

```powershell
.\venv\Scripts\python.exe exercises/week1/02_rag_roleplay.py
```

Beklenen: RAG simülasyonu çalışır, kullanıcıdan input ister.

- [ ] **Step 3: Commit**

```powershell
git add exercises/week1/02_rag_roleplay.py
git commit -m "exercise: week1/02 rag roleplay simulation"
```

---

### Task 4: Week 1 — Exercise 3 (Project Structure)

**Files:**
- Create: `exercises/week1/03_project_structure.py`

- [ ] **Step 1: Dosyayı yaz**

```python
# exercises/week1/03_project_structure.py
"""
HAFTA 1 - EGZERSİZ 3: Python Proje Yapısı
WEEK 1  - EXERCISE 3: Python Project Structure

TR: İyi bir Python projesinin nasıl düzenlenmesi gerektiğini göster.
    Modüller, import'lar ve __main__ kullanımını incele.
EN: Show how a good Python project should be organized.
    Explore modules, imports, and __main__ usage.
"""

import os
import sys


def show_project_tree(root: str, indent: int = 0, skip: list = None):
    """
    TR: Proje dizin ağacını göster (venv ve __pycache__ hariç).
    EN: Show project directory tree (excluding venv and __pycache__).
    """
    if skip is None:
        skip = ["venv", "__pycache__", ".git", ".claude", "knowledge_base.db"]

    items = sorted(os.listdir(root))
    for item in items:
        if item in skip or item.startswith("."):
            continue
        path = os.path.join(root, item)
        prefix = "    " * indent + ("📁 " if os.path.isdir(path) else "📄 ")
        print(prefix + item)
        if os.path.isdir(path) and indent < 2:
            show_project_tree(path, indent + 1, skip)


def explain_module_system():
    """
    TR: Python'un import sistemini açıkla.
    EN: Explain Python's import system.
    """
    print("\n" + "─" * 60)
    print("  MODÜL SİSTEMİ / MODULE SYSTEM")
    print("─" * 60)

    explanations = {
        "src/database.py": "SQLite bağlantısı ve DB işlemleri / SQLite connection & DB operations",
        "src/ingest.py": "Dokümanları okur, chunk'lar, embed eder / Reads docs, chunks, embeds",
        "src/retrieval.py": "Cosine similarity ile arama yapar / Searches via cosine similarity",
        "src/llm.py": "LLM'den cevap üretir / Generates answers from LLM",
        "src/foundry_client.py": "Foundry Local SDK sarmalayıcı / Foundry Local SDK wrapper",
        "app.py": "Streamlit web arayüzü / Streamlit web interface",
        "main.py": "CLI giriş noktası / CLI entry point",
    }

    for file, desc in explanations.items():
        print(f"\n  📄 {file}")
        print(f"     └─ {desc}")


def demonstrate_imports():
    """
    TR: Import'ların nasıl çalıştığını göster.
    EN: Show how imports work.
    """
    print("\n" + "─" * 60)
    print("  IMPORT NASIL ÇALIŞIR / HOW IMPORTS WORK")
    print("─" * 60)

    print("""
  # Mutlak import (önerilen) / Absolute import (recommended):
  from src.database import get_connection
  from src.retrieval import find_relevant_chunks

  # Bu satır çalışınca Python şunu yapar / When this runs Python:
  # 1. sys.path listesine bakar / Looks at sys.path list
  # 2. 'src' klasörünü bulur / Finds 'src' folder
  # 3. 'database.py' dosyasını yükler / Loads 'database.py'
  # 4. 'get_connection' fonksiyonunu alır / Gets 'get_connection' function
    """)

    print("  sys.path (Python'un arama yolları / Python's search paths):")
    for i, path in enumerate(sys.path[:5]):
        print(f"    [{i}] {path}")


def explain_main_guard():
    """
    TR: if __name__ == '__main__' ne işe yarar?
    EN: What does if __name__ == '__main__' do?
    """
    print("\n" + "─" * 60)
    print("  if __name__ == '__main__' NE İŞE YARAR?")
    print("─" * 60)
    print("""
  TR: Bu satır dosyanın doğrudan mı çalıştırıldığını,
      yoksa başka bir dosyadan import mu edildiğini kontrol eder.

  EN: This line checks whether the file is run directly,
      or imported from another file.

  # database.py dosyasını import ettiğinde / When you import database.py:
  #   __name__ = "src.database"   → if bloğu ÇALIŞMAZ / block does NOT run

  # database.py'yi doğrudan çalıştırdığında / When you run database.py directly:
  #   __name__ = "__main__"       → if bloğu ÇALIŞIR / block RUNS
    """)


if __name__ == "__main__":
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

    print("=" * 60)
    print("  HAFTA 1 / WEEK 1 — Python Proje Yapısı / Project Structure")
    print("=" * 60)

    print("\n📂 PROJE AĞACI / PROJECT TREE:")
    show_project_tree(project_root)

    explain_module_system()
    demonstrate_imports()
    explain_main_guard()

    print("\n✅ Proje yapısı incelendi / Project structure explored!")

    # ── GÖREV / TASK ─────────────────────────────────────────────────────────
    # TR: src/database.py dosyasını aç ve her fonksiyonun ne yaptığını anla.
    #     Sonra bu scriptte o fonksiyonları import edip çağır.
    # EN: Open src/database.py and understand what each function does.
    #     Then import and call those functions in this script.
```

- [ ] **Step 2: Test et**

```powershell
.\venv\Scripts\python.exe exercises/week1/03_project_structure.py
```

Beklenen: Proje ağacı ve açıklamalar terminalde görünür.

- [ ] **Step 3: Commit**

```powershell
git add exercises/week1/03_project_structure.py
git commit -m "exercise: week1/03 python project structure"
```

---

### Task 5: Week 2 — Exercise 1 (Embedding Demo)

**Files:**
- Create: `exercises/week2/01_embedding_demo.py`

- [ ] **Step 1: Dosyayı yaz**

```python
# exercises/week2/01_embedding_demo.py
"""
HAFTA 2 - EGZERSİZ 1: Embedding Nedir?
WEEK 2  - EXERCISE 1: What are Embeddings?

TR: Metni sayısal vektöre dönüştür ve benzerliği görsel olarak karşılaştır.
EN: Convert text to numeric vectors and visually compare similarity.
"""

from foundry_local_sdk import FoundryLocalManager, Configuration

MODEL = "qwen3-embedding-0.6b"

# ── Test cümleleri / Test sentences ─────────────────────────────────────────
SENTENCES = [
    "Python is a programming language",       # 0
    "Python is used for data science",         # 1 — 0'a benzer / similar to 0
    "I love eating pizza",                     # 2 — farklı / different
    "Machine learning uses algorithms",        # 3
    "Deep learning is a subset of ML",         # 4 — 3'e benzer / similar to 3
]


def get_embedding_client():
    if FoundryLocalManager.instance is None:
        config = Configuration(app_name="foundry-rag")
        FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(MODEL)
    model.download()
    model.load()
    return model.get_embedding_client()


def cosine_similarity(a: list, b: list) -> float:
    import math
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x ** 2 for x in a))
    norm_b = math.sqrt(sum(x ** 2 for x in b))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def print_similarity_matrix(sentences: list, embeddings: list):
    """
    TR: Tüm cümle çiftleri arasındaki benzerliği tablo olarak yazdır.
    EN: Print similarity between all sentence pairs as a table.
    """
    n = len(sentences)
    print("\n📊 BENZERLİK MATRİSİ / SIMILARITY MATRIX (0=farklı/different, 1=aynı/identical)")
    print()

    # Başlık satırı / Header row
    header = "         " + "".join(f"  [{i}]  " for i in range(n))
    print(header)
    print("─" * len(header))

    for i in range(n):
        row = f"  [{i}]    "
        for j in range(n):
            sim = cosine_similarity(embeddings[i], embeddings[j])
            bar = "████" if sim > 0.9 else "▓▓▓▓" if sim > 0.7 else "░░░░" if sim > 0.4 else "    "
            row += f" {bar} "
        print(row)

    print()
    print("  ████ = çok benzer/very similar (>0.9)")
    print("  ▓▓▓▓ = benzer/similar (>0.7)")
    print("  ░░░░ = biraz benzer/somewhat similar (>0.4)")
    print("       = farklı/different")


def find_most_similar_pair(sentences: list, embeddings: list):
    best_score, best_pair = -1, (0, 1)
    for i in range(len(sentences)):
        for j in range(i + 1, len(sentences)):
            score = cosine_similarity(embeddings[i], embeddings[j])
            if score > best_score:
                best_score, best_pair = score, (i, j)
    return best_pair, best_score


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 2 / WEEK 2 — Embedding Demo")
    print("=" * 60)

    print("\n[1/3] Embedding modeli yükleniyor / Loading embedding model...")
    client = get_embedding_client()
    print("      ✓ Hazır / Ready")

    print("\n[2/3] Cümleler embed ediliyor / Embedding sentences...")
    embeddings = []
    for i, sentence in enumerate(SENTENCES):
        resp = client.generate_embedding(sentence)
        vec = resp.data[0].embedding
        embeddings.append(vec)
        print(f"      [{i}] {sentence[:45]:<45} → {len(vec)} boyutlu vektör / {len(vec)}-dim vector")

    print("\n[3/3] Sonuçlar / Results:")
    print_similarity_matrix(SENTENCES, embeddings)

    pair, score = find_most_similar_pair(SENTENCES, embeddings)
    print(f"\n🏆 EN BENZER ÇİFT / MOST SIMILAR PAIR:")
    print(f"   [{pair[0]}] {SENTENCES[pair[0]]}")
    print(f"   [{pair[1]}] {SENTENCES[pair[1]]}")
    print(f"   Benzerlik / Similarity: {score:.4f}")

    print("\n✅ Embedding demo tamamlandı / Embedding demo complete!")

    # ── GÖREV / TASK ─────────────────────────────────────────────────────────
    # TR: SENTENCES listesine Türkçe cümleler ekle.
    #     Türkçe-İngilizce aynı anlama gelen cümleler benzer mi?
    # EN: Add Turkish sentences to the SENTENCES list.
    #     Are Turkish-English sentences with same meaning similar?
```

- [ ] **Step 2: Test et**

```powershell
.\venv\Scripts\python.exe exercises/week2/01_embedding_demo.py
```

Beklenen: Benzerlik matrisi terminalde görünür, en benzer çift bulunur.

- [ ] **Step 3: Commit**

```powershell
git add exercises/week2/01_embedding_demo.py
git commit -m "exercise: week2/01 embedding demo with similarity matrix"
```

---

### Task 6: Week 2 — Exercise 2 (Cosine Similarity)

**Files:**
- Create: `exercises/week2/02_cosine_similarity.py`

- [ ] **Step 1: Dosyayı yaz**

```python
# exercises/week2/02_cosine_similarity.py
"""
HAFTA 2 - EGZERSİZ 2: Cosine Similarity Sıfırdan
WEEK 2  - EXERCISE 2: Cosine Similarity From Scratch

TR: Formülü adım adım uygula, sonra numpy ile karşılaştır.
EN: Apply the formula step by step, then verify with numpy.
"""

import math
import numpy as np


# ─────────────────────────────────────────────────────────────────────────────
#  FORMÜL / FORMULA:
#
#              A · B
#  cos(θ) = ─────────────
#             |A| × |B|
#
#  A · B  = nokta çarpım   / dot product   = Σ(aᵢ × bᵢ)
#  |A|    = A'nın büyüklüğü / magnitude of A = √(Σaᵢ²)
# ─────────────────────────────────────────────────────────────────────────────


def dot_product(a: list, b: list) -> float:
    """
    TR: İki vektörün nokta çarpımı.
        Her pozisyondaki elemanları çarp ve topla.
    EN: Dot product of two vectors.
        Multiply elements at each position and sum.
    """
    return sum(ai * bi for ai, bi in zip(a, b))


def magnitude(v: list) -> float:
    """
    TR: Vektörün büyüklüğü (Euclidean norm / L2 norm).
        Her elemanın karesini al, topla, karekök çek.
    EN: Vector magnitude (Euclidean norm / L2 norm).
        Square each element, sum, take square root.
    """
    return math.sqrt(sum(vi ** 2 for vi in v))


def cosine_similarity_manual(a: list, b: list) -> float:
    """
    TR: Formülü elle uygula.
    EN: Apply the formula manually.
    """
    numerator = dot_product(a, b)
    denominator = magnitude(a) * magnitude(b)
    if denominator == 0:
        return 0.0
    return numerator / denominator


def cosine_similarity_numpy(a: list, b: list) -> float:
    """
    TR: NumPy ile hesapla (gerçek projede kullanılan yöntem).
    EN: Calculate with NumPy (method used in the real project).
    """
    va = np.array(a, dtype=np.float32)
    vb = np.array(b, dtype=np.float32)
    return float(np.dot(va, vb) / (np.linalg.norm(va) * np.linalg.norm(vb)))


def explain_step_by_step(a: list, b: list, name_a: str = "A", name_b: str = "B"):
    print(f"\n  Vektör {name_a} / Vector {name_a}: {a}")
    print(f"  Vektör {name_b} / Vector {name_b}: {b}")

    dp = dot_product(a, b)
    mag_a = magnitude(a)
    mag_b = magnitude(b)
    result = dp / (mag_a * mag_b) if mag_a * mag_b else 0

    print(f"\n  Adım 1 / Step 1 — Nokta Çarpım / Dot Product:")
    terms = " + ".join(f"({ai}×{bi})" for ai, bi in zip(a, b))
    print(f"    {terms} = {dp:.4f}")

    print(f"\n  Adım 2 / Step 2 — Büyüklükler / Magnitudes:")
    print(f"    |{name_a}| = √({' + '.join(f'{ai}²' for ai in a)}) = {mag_a:.4f}")
    print(f"    |{name_b}| = √({' + '.join(f'{bi}²' for bi in b)}) = {mag_b:.4f}")

    print(f"\n  Adım 3 / Step 3 — Bölüm / Division:")
    print(f"    {dp:.4f} ÷ ({mag_a:.4f} × {mag_b:.4f}) = {result:.4f}")

    numpy_result = cosine_similarity_numpy(a, b)
    match = "✓ DOĞRU / CORRECT" if abs(result - numpy_result) < 1e-5 else "✗ HATA / ERROR"
    print(f"\n  NumPy sonucu / result: {numpy_result:.4f} {match}")
    return result


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 2 / WEEK 2 — Cosine Similarity Sıfırdan / From Scratch")
    print("=" * 60)

    # ── Basit 2D örnekler / Simple 2D examples ───────────────────────────────
    print("\n📐 ÖRNEK 1: Aynı yön / Same direction (benzerlik=1)")
    explain_step_by_step([1, 0], [1, 0], "A", "B")

    print("\n📐 ÖRNEK 2: Dik açı / Perpendicular (benzerlik=0)")
    explain_step_by_step([1, 0], [0, 1], "A", "B")

    print("\n📐 ÖRNEK 3: Benzer vektörler / Similar vectors")
    explain_step_by_step([3, 1], [2, 1], "A", "B")

    print("\n📐 ÖRNEK 4: Boyutsuz küçük vektörler / Small dimensional vectors")
    explain_step_by_step([0.8, 0.6, 0.0], [0.7, 0.7, 0.1], "A", "B")

    # ── Yorum / Interpretation ───────────────────────────────────────────────
    print("\n" + "─" * 60)
    print("  YORUM / INTERPRETATION:")
    print("─" * 60)
    print("   1.0  = Tamamen aynı anlam / Exactly same meaning")
    print("   0.9+ = Çok benzer / Very similar")
    print("   0.7+ = Benzer / Similar")
    print("   0.5- = Alakasız / Unrelated")
    print("   0.0  = Hiç ilgisi yok / No relation")
    print("  -1.0  = Zıt anlam / Opposite meaning")

    print("\n✅ Cosine similarity anlaşıldı / Cosine similarity understood!")

    # ── GÖREV / TASK ─────────────────────────────────────────────────────────
    # TR: Kendi vektörlerini oluştur ve src/retrieval.py içindeki
    #     cosine_similarity() fonksiyonuyla karşılaştır.
    # EN: Create your own vectors and compare with the
    #     cosine_similarity() function inside src/retrieval.py.
```

- [ ] **Step 2: Test et**

```powershell
.\venv\Scripts\python.exe exercises/week2/02_cosine_similarity.py
```

Beklenen: 4 örnek için adım adım hesaplama ve NumPy doğrulaması görünür.

- [ ] **Step 3: Commit**

```powershell
git add exercises/week2/02_cosine_similarity.py
git commit -m "exercise: week2/02 cosine similarity from scratch"
```

---

### Task 7: Week 2 — Exercises 3 & 4 (SQLite + Prompt Engineering)

**Files:**
- Create: `exercises/week2/03_sqlite_sandbox.py`
- Create: `exercises/week2/04_prompt_engineering.py`

- [ ] **Step 1: SQLite sandbox yaz**

```python
# exercises/week2/03_sqlite_sandbox.py
"""
HAFTA 2 - EGZERSİZ 3: SQLite Sandbox
WEEK 2  - EXERCISE 3: SQLite Sandbox

TR: SQLite veritabanı oluştur, belge ekle, sorgula.
    Gerçek projemizdeki src/database.py'nin yaptığını elle dene.
EN: Create SQLite database, add documents, query them.
    Manually try what src/database.py does in the real project.
"""

import sqlite3
import json
import os

# ── Test veritabanı / Test database ─────────────────────────────────────────
# Gerçek DB: knowledge_base.db / Real DB: knowledge_base.db
# Test DB: sandbox.db (güvenli / safe — silebilirsin / you can delete it)
DB_PATH = os.path.join(os.path.dirname(__file__), "sandbox.db")


def create_table(conn: sqlite3.Connection):
    """
    TR: Dokümanları saklamak için tablo oluştur.
    EN: Create table to store documents.
    """
    conn.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            source    TEXT    NOT NULL,
            chunk_idx INTEGER NOT NULL,
            content   TEXT    NOT NULL,
            embedding TEXT    NOT NULL
        )
    """)
    conn.commit()
    print("  ✓ Tablo oluşturuldu / Table created: documents")


def insert_sample_data(conn: sqlite3.Connection):
    """
    TR: Örnek chunk'lar ekle (gerçek embedding yerine kısa vektörler kullan).
    EN: Insert sample chunks (use short vectors instead of real embeddings).
    """
    samples = [
        ("python_basics.txt",    0, "Python is a high-level programming language.", [0.8, 0.2, 0.1]),
        ("python_basics.txt",    1, "Python supports lists, dicts, and functions.",  [0.7, 0.3, 0.1]),
        ("rag_explained.txt",   0, "RAG retrieves documents before generating.",    [0.1, 0.9, 0.2]),
        ("foundry_guide.txt",   0, "Foundry Local runs LLMs completely offline.",   [0.2, 0.1, 0.9]),
    ]
    for source, idx, content, embedding in samples:
        conn.execute(
            "INSERT INTO documents (source, chunk_idx, content, embedding) VALUES (?, ?, ?, ?)",
            (source, idx, content, json.dumps(embedding))
        )
    conn.commit()
    print(f"  ✓ {len(samples)} satır eklendi / {len(samples)} rows inserted")


def query_examples(conn: sqlite3.Connection):
    """
    TR: Farklı SQL sorguları dene.
    EN: Try different SQL queries.
    """
    queries = [
        ("TÜM SATIRLAR / ALL ROWS",
         "SELECT id, source, content FROM documents"),
        ("SADECE BİR KAYNAK / ONLY ONE SOURCE",
         "SELECT * FROM documents WHERE source = 'python_basics.txt'"),
        ("ANAHTAR KELİME / KEYWORD SEARCH",
         "SELECT id, content FROM documents WHERE content LIKE '%Python%'"),
        ("SAYIM / COUNT",
         "SELECT COUNT(*) as toplam FROM documents"),
    ]

    for title, sql in queries:
        print(f"\n  📋 {title}")
        print(f"     SQL: {sql}")
        rows = conn.execute(sql).fetchall()
        for row in rows:
            print(f"     → {row}")


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 2 / WEEK 2 — SQLite Sandbox")
    print("=" * 60)

    print(f"\n  DB Yolu / DB Path: {DB_PATH}")

    with sqlite3.connect(DB_PATH) as conn:
        print("\n[1/3] Tablo oluşturuluyor / Creating table...")
        create_table(conn)

        print("\n[2/3] Veri ekleniyor / Inserting data...")
        insert_sample_data(conn)

        print("\n[3/3] Sorgular çalıştırılıyor / Running queries...")
        query_examples(conn)

    print(f"\n  ✓ Veritabanı kaydedildi / Database saved: {DB_PATH}")
    print("\n✅ SQLite sandbox tamamlandı / SQLite sandbox complete!")

    # ── GÖREV / TASK ─────────────────────────────────────────────────────────
    # TR: knowledge_base.db dosyasını aç (projenin ana DB'si) ve
    #     gerçek chunk'ları sorgula: SELECT * FROM documents LIMIT 5
    # EN: Open knowledge_base.db (the project's main DB) and
    #     query real chunks: SELECT * FROM documents LIMIT 5
```

- [ ] **Step 2: Prompt Engineering yaz**

```python
# exercises/week2/04_prompt_engineering.py
"""
HAFTA 2 - EGZERSİZ 4: Prompt Engineering
WEEK 2  - EXERCISE 4: Prompt Engineering

TR: Aynı soruya 3 farklı prompt dene, cevapları karşılaştır.
EN: Try 3 different prompts for the same question, compare answers.
"""

from foundry_local_sdk import FoundryLocalManager, Configuration

MODEL = "phi-3.5-mini"
QUESTION = "What is machine learning?"


def get_chat_client():
    if FoundryLocalManager.instance is None:
        config = Configuration(app_name="foundry-rag")
        FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(MODEL)
    model.download()
    model.load()
    return model.get_chat_client()


# ── 3 Farklı Prompt Stratejisi / 3 Different Prompt Strategies ──────────────
PROMPTS = [
    {
        "name": "1️⃣  Sadece Soru / Just a Question (No System Prompt)",
        "system": None,
        "user": QUESTION,
        "beklenti": "Model kendi bilgisinden cevap verir, uzun ve genel / Model answers from own knowledge, long and general"
    },
    {
        "name": "2️⃣  Sistem Promptu Ekle / Add System Prompt",
        "system": "You are a teacher explaining to a 10-year-old. Use simple words and one example.",
        "user": QUESTION,
        "beklenti": "Model çocuk diline uyar, kısa ve basit / Model adapts to child language, short and simple"
    },
    {
        "name": "3️⃣  RAG Stili / RAG-Style (Context + Instruction)",
        "system": (
            "Answer ONLY using the context below. "
            "If the answer is not in the context, say 'I don't know'.\n\n"
            "CONTEXT:\nMachine learning is a subset of AI where computers learn patterns from data "
            "without being explicitly programmed. It uses algorithms to find patterns."
        ),
        "user": QUESTION,
        "beklenti": "Model SADECE bağlamı kullanır, dışarıdan bilgi katmaz / Model uses ONLY context, adds no outside knowledge"
    },
]


def ask(client, system: str | None, user: str) -> str:
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": user})
    resp = client.complete_chat(messages)
    return resp.choices[0].message.content


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 2 / WEEK 2 — Prompt Engineering Deneyleri / Experiments")
    print("=" * 60)
    print(f"\n  Soru / Question: '{QUESTION}'")
    print(f"  Aynı soru 3 farklı prompt ile test edilecek.")
    print(f"  Same question will be tested with 3 different prompts.\n")

    client = get_chat_client()
    results = []

    for i, prompt_config in enumerate(PROMPTS):
        print(f"\n{'═'*60}")
        print(f"  {prompt_config['name']}")
        print(f"  💡 Beklenti / Expected: {prompt_config['beklenti']}")
        if prompt_config["system"]:
            print(f"\n  SYSTEM: {prompt_config['system'][:100]}...")
        print(f"  USER: {prompt_config['user']}")
        print(f"{'─'*60}")
        print("  Cevap bekleniyor / Waiting for answer...")
        answer = ask(client, prompt_config["system"], prompt_config["user"])
        print(f"\n  CEVAP / ANSWER:\n  {answer}")
        results.append({"prompt": prompt_config["name"], "answer": answer})

    print(f"\n{'═'*60}")
    print("  📊 KARŞILAŞTIRMA / COMPARISON")
    print(f"{'═'*60}")
    for r in results:
        word_count = len(r["answer"].split())
        print(f"\n  {r['prompt']}")
        print(f"  Kelime sayısı / Word count: {word_count}")
        print(f"  İlk 80 karakter / First 80 chars: {r['answer'][:80]}...")

    print("\n✅ Prompt engineering deneyleri tamamlandı / Experiments complete!")

    # ── GÖREV / TASK ─────────────────────────────────────────────────────────
    # TR: app.py içindeki system prompt'u bul (src/llm.py).
    #     Onu değiştir ve RAG chatbot'un cevabının nasıl değiştiğini gözlemle.
    # EN: Find the system prompt in app.py (src/llm.py).
    #     Change it and observe how the RAG chatbot's answers change.
```

- [ ] **Step 3: Test et**

```powershell
.\venv\Scripts\python.exe exercises/week2/03_sqlite_sandbox.py
.\venv\Scripts\python.exe exercises/week2/04_prompt_engineering.py
```

Beklenen: SQLite tablosu oluşur ve sorgulanır; 3 farklı prompt cevabı yan yana görünür.

- [ ] **Step 4: Commit**

```powershell
git add exercises/week2/03_sqlite_sandbox.py exercises/week2/04_prompt_engineering.py
git commit -m "exercise: week2/03 sqlite sandbox + week2/04 prompt engineering"
```

---

### Task 8: Handbook (TR+EN Markdown)

**Files:**
- Create: `handbook/week1_rag_foundations.md`
- Create: `handbook/week2_embeddings_sqlite.md`
- Create: `handbook/glossary.md`

- [ ] **Step 1: week1_rag_foundations.md yaz**

```markdown
# Hafta 1: RAG Temelleri / Week 1: RAG Foundations

## RAG Nedir? / What is RAG?

**TR:** RAG (Retrieval-Augmented Generation), bir yapay zeka tasarım desenidir.
Büyük dil modeli (LLM) cevap üretmeden önce ilgili belgeleri **getirir**,
prompt'u bu bilgiyle **zenginleştirir**, ardından cevabı **üretir**.

**EN:** RAG (Retrieval-Augmented Generation) is an AI design pattern.
Before generating an answer, the LLM **retrieves** relevant documents,
**augments** the prompt with this information, then **generates** the answer.

```
KULLANICI SORUSU / USER QUESTION
         ↓
   [1. RETRIEVE]  → Vektör araması / Vector search → Top-3 chunk
         ↓
   [2. AUGMENT]   → Prompt = Soru + Bağlam / Question + Context
         ↓
   [3. GENERATE]  → LLM cevap üretir / LLM generates answer
         ↓
   KAYNAKLARA DAYALI CEVAP / SOURCE-GROUNDED ANSWER
```

## Neden RAG? / Why RAG?

| Sorun / Problem | RAG Çözümü / RAG Solution |
|-----------------|--------------------------|
| LLM yanlış bilgi üretir (hallucination) | Cevap belgelere dayanır |
| LLM güncel bilgiye sahip değil | Yeni belge eklemek yeterli |
| Özel/gizli verilerle çalışmak zor | Veri buluta gönderilmez |
| Kaynak gösterilemiyor | Her cevap kaynakla gelir |

## Microsoft Foundry Local Nedir? / What is Foundry Local?

**TR:** Foundry Local, LLM'leri tamamen cihaz üzerinde çalıştıran bir Microsoft çözümüdür.
Bulut hesabı, GPU veya internet bağlantısı gerekmez (ilk model indirmesi hariç).

**EN:** Foundry Local is a Microsoft solution that runs LLMs entirely on-device.
No cloud account, GPU, or internet connection is needed (except for initial model download).

**Desteklenen Modeller / Supported Models:**
- `phi-3.5-mini` — Sohbet / Chat (3.8B parametre / parameters)
- `qwen3-embedding-0.6b` — Embedding (0.6B parametre / parameters)

## Kurulum / Installation

```bash
# 1. Foundry Local Runtime
winget install Microsoft.FoundryLocal   # Windows
brew install microsoft/foundry-local/foundry-local  # macOS

# 2. Python SDK
pip install foundry-local-sdk

# 3. Doğrulama / Verify
python exercises/week1/01_hello_foundry.py
```

## Egzersizler / Exercises

- [ ] `exercises/week1/01_hello_foundry.py` — LLM ile ilk bağlantı
- [ ] `exercises/week1/02_rag_roleplay.py` — RAG'ı elle simüle et
- [ ] `exercises/week1/03_project_structure.py` — Proje yapısını incele

## Hafta 1 Soruları / Week 1 Questions

1. RAG'ın 3 adımını Türkçe açıkla.
2. Foundry Local'in 2 avantajını say.
3. `if __name__ == "__main__"` neden kullanılır?
```

- [ ] **Step 2: week2_embeddings_sqlite.md yaz**

```markdown
# Hafta 2: Embedding & SQLite / Week 2: Embeddings & SQLite

## Embedding Nedir? / What is an Embedding?

**TR:** Embedding, metni sayısal bir vektöre dönüştürür.
Anlamca benzer metinler → birbirine yakın vektörler.
Bu sayede bilgisayar "anlam benzerliğini" ölçebilir.

**EN:** An embedding converts text into a numerical vector.
Semantically similar texts → nearby vectors.
This allows computers to measure "semantic similarity."

```
"Python bir programlama dilidir"  → [0.82, 0.11, 0.34, ...]  ← Birbirine yakın
"Python is a programming language" → [0.79, 0.13, 0.31, ...]  ← Close to each other

"Pizza çok lezzetli"               → [0.02, 0.91, 0.55, ...]  ← Uzak / Far
```

## Cosine Similarity

**Formül / Formula:**

```
            A · B
cos(θ) = ─────────────
           |A| × |B|
```

**Değer Aralığı / Value Range:**
- `1.0` = Tamamen aynı anlam / Exactly same meaning
- `0.9+` = Çok benzer / Very similar  
- `0.5-` = Alakasız / Unrelated
- `0.0` = Hiç ilgisi yok / No relation

**Hesaplama / Calculation:**
```python
# Adım 1: Nokta çarpım / Dot product
dot = sum(a[i] * b[i] for i in range(len(a)))

# Adım 2: Büyüklükler / Magnitudes
mag_a = math.sqrt(sum(x**2 for x in a))
mag_b = math.sqrt(sum(x**2 for x in b))

# Adım 3: Bölüm / Division
similarity = dot / (mag_a * mag_b)
```

## SQLite Neden? / Why SQLite?

| Özellik / Feature | SQLite | PostgreSQL |
|-------------------|--------|-----------|
| Kurulum / Setup | Yok / None | Sunucu gerekli / Server required |
| Dosya | Tek .db dosyası / Single .db file | Dizin yapısı / Directory |
| Bağlantı | `sqlite3.connect("file.db")` | Host + port + auth |
| Hız (küçük veri) | ✅ Çok hızlı / Very fast | Yeterli / Sufficient |
| Çevrimdışı | ✅ Evet / Yes | ✅ Evet / Yes |

**Neden bu proje için ideal / Why ideal for this project:**
Tek bir dosyada hem metin hem embedding vektörlerini saklayabiliriz.
We can store both text and embedding vectors in a single file.

## Prompt Engineering Temelleri / Basics

**System Prompt:** Modele rolünü söyler / Tells the model its role
**User Prompt:** Kullanıcının sorusunu içerir / Contains the user's question

```python
messages = [
    {"role": "system", "content": "Sen yardımcı bir AI asistansın..."},
    {"role": "user",   "content": "Python nedir?"}
]
```

**İyi Prompt İlkeleri / Good Prompt Principles:**
1. Net talimatlar ver / Give clear instructions
2. Bağlam sağla / Provide context
3. Bilmiyorsa söylemesini iste / Ask it to say if it doesn't know
4. Kaynak göstermesini iste / Ask it to cite sources

## Egzersizler / Exercises

- [ ] `exercises/week2/01_embedding_demo.py` — Benzerlik matrisi
- [ ] `exercises/week2/02_cosine_similarity.py` — Sıfırdan uygulama
- [ ] `exercises/week2/03_sqlite_sandbox.py` — SQL pratiği
- [ ] `exercises/week2/04_prompt_engineering.py` — Prompt deneyleri

## Hafta 2 Soruları / Week 2 Questions

1. Cosine similarity neden `-1` ile `1` arasındadır?
2. SQLite'ı bir sunucuya ihtiyaç duymadan kullanabilmemizin sebebi nedir?
3. System prompt ile User prompt arasındaki fark nedir?
```

- [ ] **Step 3: glossary.md yaz**

```markdown
# Terimler Sözlüğü / Glossary

| TR Terim | EN Term | Açıklama / Explanation |
|----------|---------|----------------------|
| Büyük Dil Modeli | Large Language Model (LLM) | Metin üreten büyük yapay zeka modeli |
| Çıkarım | Inference | Modelin bir soruya cevap üretmesi |
| Gömme | Embedding | Metnin sayısal vektör temsili |
| Vektör | Vector | Sayı dizisi, koordinat |
| Benzerlik | Similarity | İki vektör arasındaki yakınlık ölçüsü |
| Cosine Similarity | Cosine Similarity | Vektörler arasındaki açıya dayalı benzerlik |
| Parça | Chunk | Büyük metnin küçük parçaya bölünmüş hali |
| Bağlam | Context | LLM'e soru ile birlikte verilen ek bilgi |
| Halüsinasyon | Hallucination | LLM'in yanlış/uydurulmuş bilgi üretmesi |
| Sistem Promptu | System Prompt | Modelin davranışını belirleyen talimat |
| Kullanıcı Promptu | User Prompt | Kullanıcının sorduğu soru |
| Veritabanı | Database | Verilerin düzenli saklandığı sistem |
| SQLite | SQLite | Sunucusuz, dosya tabanlı veritabanı |
| Vektör Araması | Vector Search | Benzer vektörleri bulma işlemi |
| Retrieval | Retrieval | İlgili belgeleri geri getirme |
| Augmentation | Augmentation | Prompt'u bağlamla zenginleştirme |
| Generation | Generation | LLM'in cevap üretmesi |
| RAG | RAG | Retrieve-Augment-Generate deseni |
| Token | Token | LLM'in işlediği en küçük metin birimi |
| Bağlam Penceresi | Context Window | LLM'in aynı anda işleyebildiği max token sayısı |
| Kuantizasyon | Quantization | Model ağırlıklarını küçültme tekniği |
| ONNX | ONNX | Makine öğrenmesi model format standardı |
| SDK | SDK | Software Development Kit — yazılım geliştirme kiti |
| API | API | Application Programming Interface |
| Nokta Çarpım | Dot Product | İki vektörün her elemanını çarpıp toplama |
| Büyüklük | Magnitude | Vektörün uzunluğu (L2 norm) |
| Önbellek | Cache | Hızlı erişim için saklanan veri |
| Çevrimdışı | Offline | İnternet bağlantısı olmadan çalışma |
| Parametre | Parameter | Modelin eğitim sırasında öğrendiği ağırlık |
| Çıktı | Output | Programın veya modelin ürettiği sonuç |
```

- [ ] **Step 4: Commit**

```powershell
git add handbook/
git commit -m "handbook: add week1, week2 guides and glossary (TR+EN)"
```

---

### Task 9: Quiz + Answer Keys

**Files:**
- Create: `tests/week1_quiz.md`
- Create: `tests/week2_quiz.md`
- Create: `tests/answers/week1_answers.md`
- Create: `tests/answers/week2_answers.md`

- [ ] **Step 1: week1_quiz.md yaz**

```markdown
# Hafta 1 Quiz / Week 1 Quiz

**Süre / Time:** 20 dakika / minutes  
**Toplam / Total:** 20 puan / points

---

## Bölüm A: Çoktan Seçmeli / Section A: Multiple Choice (10 puan / points)

**1.** RAG kısaltması neyi ifade eder? / What does RAG stand for?

- [ ] a) Random Access Generation
- [ ] b) Retrieval-Augmented Generation ✓
- [ ] c) Rapid AI Generation
- [ ] d) Recursive Augmented Grammar

**2.** Foundry Local'in en önemli özelliği nedir? / What is Foundry Local's most important feature?

- [ ] a) Bulut tabanlı çalışır / Works on cloud
- [ ] b) Sadece GPU ile çalışır / Only works with GPU
- [ ] c) İnternet bağlantısı gerektirmez (çıkarım için) / No internet needed (for inference) ✓
- [ ] d) Yalnızca Windows'ta çalışır / Only works on Windows

**3.** RAG'ın doğru adım sırası hangisidir? / What is the correct step order of RAG?

- [ ] a) Generate → Retrieve → Augment
- [ ] b) Augment → Generate → Retrieve
- [ ] c) Retrieve → Augment → Generate ✓
- [ ] d) Retrieve → Generate → Augment

**4.** `if __name__ == "__main__":` ne zaman çalışır? / When does `if __name__ == "__main__":` run?

- [ ] a) Dosya başka bir dosyadan import edildiğinde / When file is imported from another file
- [ ] b) Dosya doğrudan çalıştırıldığında / When file is run directly ✓
- [ ] c) Her zaman / Always
- [ ] d) Hiçbir zaman / Never

**5.** `requirements.txt` dosyasının amacı nedir? / What is the purpose of `requirements.txt`?

- [ ] a) Proje açıklamasını içerir / Contains project description
- [ ] b) Python sürümünü belirtir / Specifies Python version
- [ ] c) Gerekli paketleri listeler / Lists required packages ✓
- [ ] d) Test sonuçlarını saklar / Stores test results

---

## Bölüm B: Açık Uçlu / Section B: Open-Ended (10 puan / points)

**6.** (2 puan) RAG, doğrudan LLM kullanımından neden daha doğru sonuçlar verir?  
Why does RAG give more accurate results than direct LLM use?

_Cevabınız / Your answer:_

---

**7.** (2 puan) Foundry Local'in bir avantajı ve bir dezavantajını yaz.  
Write one advantage and one disadvantage of Foundry Local.

_Avantaj / Advantage:_  
_Dezavantaj / Disadvantage:_

---

**8.** (2 puan) `src/` klasörünün amacı nedir? Neden tüm kodu tek dosyaya yazmıyoruz?  
What is the purpose of the `src/` folder? Why don't we write all code in one file?

_Cevabınız / Your answer:_

---

**9.** (2 puan) Aşağıdaki kodda hata var mı? Varsa düzelt:  
Is there an error in the code below? If so, fix it:

```python
def greet(name):
    print("Hello " + name)

if __name__ == "__main__":
    greet(123)
```

_Cevabınız / Your answer:_

---

**10.** (2 puan) RAG'ın "hallucination" sorununu nasıl çözdüğünü kendi cümlelerinle açıkla.  
Explain in your own words how RAG solves the "hallucination" problem.

_Cevabınız / Your answer:_
```

- [ ] **Step 2: week2_quiz.md yaz**

```markdown
# Hafta 2 Quiz / Week 2 Quiz

**Süre / Time:** 25 dakika / minutes  
**Toplam / Total:** 20 puan / points

---

## Bölüm A: Çoktan Seçmeli / Section A: Multiple Choice (10 puan / points)

**1.** Cosine similarity değeri kaç ile kaç arasındadır? / Between which values does cosine similarity range?

- [ ] a) 0 ile 100 / 0 to 100
- [ ] b) -1 ile 1 ✓
- [ ] c) 0 ile 1
- [ ] d) -∞ ile +∞

**2.** İki vektörün cosine similarity değeri 1.0 ise ne anlama gelir?  
If cosine similarity of two vectors is 1.0, what does it mean?

- [ ] a) Vektörler tamamen zıt / Vectors are completely opposite
- [ ] b) Vektörler dik açılı / Vectors are perpendicular
- [ ] c) Vektörler tamamen aynı yönde / Vectors are in exactly the same direction ✓
- [ ] d) Vektörler ilgisiz / Vectors are unrelated

**3.** SQLite'ın en büyük avantajı nedir? / What is SQLite's biggest advantage?

- [ ] a) Çok kullanıcı destekler / Supports many users
- [ ] b) Ayrı sunucu gerektirmez / Requires no separate server ✓
- [ ] c) En hızlı veritabanıdır / Is the fastest database
- [ ] d) Yalnızca sayısal veri saklar / Stores only numerical data

**4.** RAG'da embedding modeli ne için kullanılır? / What is the embedding model used for in RAG?

- [ ] a) Cevap üretmek / Generating answers
- [ ] b) Metin ve sorguları vektöre dönüştürmek / Converting text and queries to vectors ✓
- [ ] c) Veritabanı sorguları için / For database queries
- [ ] d) Kullanıcı arayüzü için / For user interface

**5.** System prompt ne işe yarar? / What does a system prompt do?

- [ ] a) Kullanıcının sorusunu içerir / Contains the user's question
- [ ] b) Veritabanı bağlantısını yönetir / Manages database connection
- [ ] c) Modelin davranışını ve rolünü belirler / Defines the model's behavior and role ✓
- [ ] d) Model indirmesi için kullanılır / Used for model download

---

## Bölüm B: Açık Uçlu / Section B: Open-Ended (10 puan / points)

**6.** (3 puan) Cosine similarity formülünü yaz ve her terimi açıkla.  
Write the cosine similarity formula and explain each term.

_Cevabınız / Your answer:_

---

**7.** (2 puan) Embedding neden düz metin aramadan (LIKE '%keyword%') daha iyidir?  
Why is embedding better than plain text search (LIKE '%keyword%')?

_Cevabınız / Your answer:_

---

**8.** (2 puan) Bu SQL sorgusunun ne yaptığını açıkla:  
Explain what this SQL query does:

```sql
SELECT content FROM documents WHERE source = 'rag_explained.txt' ORDER BY chunk_idx
```

_Cevabınız / Your answer:_

---

**9.** (1 puan) Aşağıdaki prompt daha iyi bir cevap almak için nasıl iyileştirilebilir?  
How can the prompt below be improved to get a better answer?

```
messages = [{"role": "user", "content": "Tell me about AI"}]
```

_Cevabınız / Your answer:_

---

**10.** (2 puan) Neden embedding vektörü olarak 3 sayı yeterli olmaz, gerçekte binlerce boyut kullanılır?  
Why aren't 3 numbers enough as an embedding vector; why are thousands of dimensions used in practice?

_Cevabınız / Your answer:_
```

- [ ] **Step 3: Cevap anahtarlarını yaz (`tests/answers/` içine)**

İçerik olarak her soruya: doğru cevap + neden bu cevap + kavram referansı içersin.

- [ ] **Step 4: Commit**

```powershell
git add tests/
git commit -m "tests: add week1 and week2 quizzes with answer keys (TR+EN)"
```

---

### Task 10: Streamlit Page 1 — 📖 Learn

**Files:**
- Create: `pages/1_📖_Learn.py`

- [ ] **Step 1: Dosyayı yaz**

```python
# pages/1_📖_Learn.py
"""Hafta 1 ve 2 interaktif öğrenme modülü / Week 1 & 2 interactive learning module"""
import streamlit as st

st.set_page_config(page_title="Learn | RAG Assistant", page_icon="📖", layout="wide")

# ── Dil seçimi / Language selection ─────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

col1, col2 = st.columns([8, 2])
with col1:
    st.title("📖 Öğren / Learn")
with col2:
    if st.button("🇹🇷 TR" if st.session_state["lang"] == "EN" else "🇬🇧 EN"):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

# ── İçerik / Content ─────────────────────────────────────────────────────────
week1_tab, week2_tab = st.tabs([
    "📅 Hafta 1 / Week 1" if TR else "📅 Week 1",
    "📅 Hafta 2 / Week 2" if TR else "📅 Week 2"
])

# ════════════════════════════════════════════════════════
# HAFTA 1 / WEEK 1
# ════════════════════════════════════════════════════════
with week1_tab:
    st.header("RAG ve Foundry Local" if TR else "RAG & Foundry Local")

    # ── Konu 1: RAG ──────────────────────────────────────
    with st.expander("🔍 RAG Nedir? / What is RAG?", expanded=True):
        if TR:
            st.markdown("""
**RAG (Retrieval-Augmented Generation)**, bir yapay zeka tasarım desenidir.
LLM'ler mükemmel değildir — sorduğun şeyi bilmeyebilir veya yanlış cevap verebilir (hallucination).

RAG bu sorunu şöyle çözer:

1. **Retrieve (Getir)** → Soruyla alakalı belgeleri vektör aramasıyla bul
2. **Augment (Zenginleştir)** → Bulunan belgeleri soruyla birleştir (prompt)
3. **Generate (Üret)** → LLM bu bağlamı kullanarak doğru ve kaynaklı cevap üretir
            """)
        else:
            st.markdown("""
**RAG (Retrieval-Augmented Generation)** is an AI design pattern.
LLMs aren't perfect — they may not know what you ask or give wrong answers (hallucination).

RAG solves this by:

1. **Retrieve** → Find relevant documents via vector search
2. **Augment** → Combine found documents with the question (prompt)
3. **Generate** → LLM uses this context to produce accurate, sourced answers
            """)

        st.code("""
# RAG akışı / RAG flow
soru = "Python nedir?"

# 1. Embedding ile arama / Search with embedding
ilgili_belgeler = vektor_ara(soru, top_k=3)

# 2. Prompt oluştur / Build prompt
prompt = f"Bağlam: {ilgili_belgeler}\\n\\nSoru: {soru}"

# 3. LLM'den cevap al / Get answer from LLM
cevap = llm.complete(prompt)
        """, language="python")

        st.info("🧪 " + ("Egzersiz: `exercises/week1/02_rag_roleplay.py`" if TR else "Exercise: `exercises/week1/02_rag_roleplay.py`"))

    # ── Konu 2: Foundry Local ────────────────────────────
    with st.expander("🖥️ Foundry Local" if TR else "🖥️ Foundry Local"):
        if TR:
            col_a, col_b = st.columns(2)
            with col_a:
                st.markdown("**✅ Avantajlar**")
                st.markdown("- İnternet gerekmez (çıkarım sırasında)\n- GPU zorunlu değil\n- Veri gizliliği\n- Ücretsiz kullanım")
            with col_b:
                st.markdown("**⚠️ Dezavantajlar**")
                st.markdown("- İlk indirme internet gerektirir\n- Bulut modellerinden yavaş\n- Disk alanı gerekir (~3GB)")
        else:
            col_a, col_b = st.columns(2)
            with col_a:
                st.markdown("**✅ Advantages**")
                st.markdown("- No internet needed (during inference)\n- No GPU required\n- Data privacy\n- Free to use")
            with col_b:
                st.markdown("**⚠️ Disadvantages**")
                st.markdown("- Initial download requires internet\n- Slower than cloud models\n- Disk space needed (~3GB)")

        st.code("pip install foundry-local-sdk", language="bash")
        st.info("🧪 " + ("Egzersiz: `exercises/week1/01_hello_foundry.py`" if TR else "Exercise: `exercises/week1/01_hello_foundry.py`"))

    # ── Konu 3: Python Proje Yapısı ──────────────────────
    with st.expander("🐍 Python Proje Yapısı / Project Structure" if TR else "🐍 Python Project Structure"):
        st.code("""
foundry-local-rag/
├── app.py          # Streamlit web arayüzü / web interface
├── main.py         # CLI giriş noktası / CLI entry point
├── requirements.txt
├── src/
│   ├── database.py   # SQLite işlemleri / SQLite operations
│   ├── ingest.py     # Belge yükleme / Document loading
│   ├── retrieval.py  # Vektör arama / Vector search
│   └── llm.py        # LLM entegrasyonu / LLM integration
├── exercises/      # Öğrenci egzersizleri / Student exercises
└── handbook/       # El kitabı / Student handbook
        """, language="text")
        st.info("🧪 " + ("Egzersiz: `exercises/week1/03_project_structure.py`" if TR else "Exercise: `exercises/week1/03_project_structure.py`"))

    st.divider()
    with st.expander("📋 Hafta 1 Kontrol Listesi / Week 1 Checklist" if TR else "📋 Week 1 Checklist"):
        st.checkbox("Foundry Local kuruldu / Foundry Local installed")
        st.checkbox("`01_hello_foundry.py` çalıştırıldı / run")
        st.checkbox("RAG roleplay egzersizi yapıldı / done")
        st.checkbox("Proje yapısı incelendi / explored")

# ════════════════════════════════════════════════════════
# HAFTA 2 / WEEK 2
# ════════════════════════════════════════════════════════
with week2_tab:
    st.header("Embedding, Cosine Similarity, SQLite, Prompt Engineering")

    # ── Konu 1: Embedding ────────────────────────────────
    with st.expander("🧮 Embedding Nedir? / What is an Embedding?", expanded=True):
        if TR:
            st.markdown("""
**Embedding**, metni sayısal bir vektöre dönüştürür.
Anlamca benzer metinler, birbirine yakın vektörler üretir.
""")
        else:
            st.markdown("""
**Embedding** converts text into a numerical vector.
Semantically similar texts produce nearby vectors.
""")
        col_a, col_b = st.columns(2)
        with col_a:
            st.code('"Python programlama dilidir"\n→ [0.82, 0.11, 0.34, 0.56, ...]', language="text")
        with col_b:
            st.code('"Python is a programming language"\n→ [0.79, 0.13, 0.31, 0.55, ...]', language="text")
        st.success("✓ " + ("Bu iki vektör birbirine çok yakın → Cosine Similarity ~0.98" if TR else "These two vectors are very close → Cosine Similarity ~0.98"))
        st.info("🧪 " + ("Egzersiz: `exercises/week2/01_embedding_demo.py`" if TR else "Exercise: `exercises/week2/01_embedding_demo.py`"))

    # ── Konu 2: Cosine Similarity ─────────────────────────
    with st.expander("📐 Cosine Similarity"):
        st.latex(r"\cos(\theta) = \frac{A \cdot B}{|A| \times |B|}")
        if TR:
            st.markdown("""
| Değer | Anlam |
|-------|-------|
| 1.0 | Tamamen aynı anlam |
| 0.9+ | Çok benzer |
| 0.5- | Alakasız |
| 0.0 | Hiç ilgisi yok |
""")
        else:
            st.markdown("""
| Value | Meaning |
|-------|---------|
| 1.0 | Exactly same meaning |
| 0.9+ | Very similar |
| 0.5- | Unrelated |
| 0.0 | No relation |
""")
        st.info("🧪 " + ("Egzersiz: `exercises/week2/02_cosine_similarity.py`" if TR else "Exercise: `exercises/week2/02_cosine_similarity.py`"))

    # ── Konu 3: SQLite ────────────────────────────────────
    with st.expander("🗄️ SQLite"):
        st.code("""
import sqlite3, json

# Bağlan / Connect
conn = sqlite3.connect("knowledge_base.db")

# Oluştur / Create
conn.execute(\"\"\"
    CREATE TABLE IF NOT EXISTS documents (
        id        INTEGER PRIMARY KEY,
        source    TEXT,
        content   TEXT,
        embedding TEXT
    )
\"\"\")

# Ekle / Insert
conn.execute("INSERT INTO documents VALUES (?,?,?,?)",
    (None, "file.txt", "Python is great", json.dumps([0.8, 0.2])))

# Sorgula / Query
rows = conn.execute("SELECT * FROM documents").fetchall()
        """, language="python")
        st.info("🧪 " + ("Egzersiz: `exercises/week2/03_sqlite_sandbox.py`" if TR else "Exercise: `exercises/week2/03_sqlite_sandbox.py`"))

    # ── Konu 4: Prompt Engineering ────────────────────────
    with st.expander("✍️ Prompt Engineering"):
        if TR:
            st.markdown("**System prompt:** Modele rolünü söyler  \n**User prompt:** Kullanıcının sorusu")
        else:
            st.markdown("**System prompt:** Tells the model its role  \n**User prompt:** The user's question")
        st.code("""
messages = [
    {
        "role": "system",
        "content": "Sen yardımcı bir AI asistansın. "
                   "Cevaplarını SADECE verilen bağlamdan ver. "
                   "Bilmiyorsan 'Bilmiyorum' de."
    },
    {
        "role": "user",
        "content": f"Bağlam:\\n{context}\\n\\nSoru: {question}"
    }
]
        """, language="python")
        st.info("🧪 " + ("Egzersiz: `exercises/week2/04_prompt_engineering.py`" if TR else "Exercise: `exercises/week2/04_prompt_engineering.py`"))

    st.divider()
    with st.expander("📋 Hafta 2 Kontrol Listesi / Week 2 Checklist" if TR else "📋 Week 2 Checklist"):
        st.checkbox("Embedding demo çalıştırıldı / Embedding demo run")
        st.checkbox("Cosine similarity formülü anlaşıldı / Formula understood")
        st.checkbox("SQLite sandbox tamamlandı / SQLite sandbox complete")
        st.checkbox("3 farklı prompt denendi / 3 prompts tried")
```

- [ ] **Step 2: Test et — sayfanın görünüp görünmediğini kontrol et**

Streamlit zaten çalışıyorsa tarayıcıda sidebar'da `📖 Learn` sekmesini kontrol et. Yoksa:
```powershell
.\venv\Scripts\python.exe -m streamlit run app.py
```

- [ ] **Step 3: Commit**

```powershell
git add pages/1_📖_Learn.py
git commit -m "feat: add Learn page with bilingual TR/EN content (Week 1 & 2)"
```

---

### Task 11: Streamlit Page 2 — 🔬 Exercises

**Files:**
- Create: `pages/2_🔬_Exercises.py`

- [ ] **Step 1: Dosyayı yaz**

```python
# pages/2_🔬_Exercises.py
"""Exercise scriptlerini tarayıcıdan çalıştır / Run exercise scripts from the browser"""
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
    if st.button("🇹🇷 TR" if st.session_state["lang"] == "EN" else "🇬🇧 EN"):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

PYTHON = sys.executable
BASE = os.path.dirname(os.path.dirname(__file__))

EXERCISES = [
    {
        "week": "Hafta 1 / Week 1" if TR else "Week 1",
        "items": [
            {
                "title": "01 — Hello Foundry Local",
                "file": "exercises/week1/01_hello_foundry.py",
                "desc": "Foundry Local SDK ile ilk bağlantı." if TR else "First connection with Foundry Local SDK.",
                "timeout": 120,
                "needs_foundry": True,
            },
            {
                "title": "02 — RAG Roleplay",
                "file": "exercises/week1/02_rag_roleplay.py",
                "desc": "RAG akışını elle simüle et." if TR else "Simulate the RAG flow manually.",
                "timeout": 30,
                "needs_foundry": False,
            },
            {
                "title": "03 — Project Structure",
                "file": "exercises/week1/03_project_structure.py",
                "desc": "Python proje yapısını incele." if TR else "Explore the Python project structure.",
                "timeout": 15,
                "needs_foundry": False,
            },
        ]
    },
    {
        "week": "Hafta 2 / Week 2" if TR else "Week 2",
        "items": [
            {
                "title": "01 — Embedding Demo",
                "file": "exercises/week2/01_embedding_demo.py",
                "desc": "Cümleleri embed et ve benzerliği gör." if TR else "Embed sentences and see similarity.",
                "timeout": 120,
                "needs_foundry": True,
            },
            {
                "title": "02 — Cosine Similarity",
                "file": "exercises/week2/02_cosine_similarity.py",
                "desc": "Formülü sıfırdan uygula." if TR else "Apply the formula from scratch.",
                "timeout": 15,
                "needs_foundry": False,
            },
            {
                "title": "03 — SQLite Sandbox",
                "file": "exercises/week2/03_sqlite_sandbox.py",
                "desc": "Veritabanı oluştur ve sorgula." if TR else "Create and query a database.",
                "timeout": 15,
                "needs_foundry": False,
            },
            {
                "title": "04 — Prompt Engineering",
                "file": "exercises/week2/04_prompt_engineering.py",
                "desc": "3 farklı prompt stratejisini karşılaştır." if TR else "Compare 3 different prompt strategies.",
                "timeout": 180,
                "needs_foundry": True,
            },
        ]
    }
]


def run_script(script_path: str, timeout: int) -> tuple[str, bool]:
    full_path = os.path.join(BASE, script_path)
    try:
        result = subprocess.run(
            [PYTHON, full_path],
            capture_output=True, text=True,
            timeout=timeout, cwd=BASE,
            input="What is RAG?\n"  # 02_rag_roleplay için default input
        )
        output = result.stdout
        if result.stderr:
            output += f"\n[STDERR]:\n{result.stderr}"
        return output, result.returncode == 0
    except subprocess.TimeoutExpired:
        return f"⏱️ Zaman aşımı / Timeout ({timeout}s)", False
    except Exception as e:
        return f"❌ Hata / Error: {e}", False


for week_data in EXERCISES:
    st.header(week_data["week"])
    for ex in week_data["items"]:
        with st.expander(f"📄 {ex['title']}"):
            st.caption(ex["desc"])
            if ex["needs_foundry"]:
                st.info("⚡ " + ("Bu egzersiz Foundry Local modellerini kullanır — ilk çalıştırmada yavaş olabilir." if TR else "This exercise uses Foundry Local models — may be slow on first run."))

            col_a, col_b = st.columns([1, 3])
            with col_a:
                run_btn = st.button(
                    "▶ Çalıştır / Run" if TR else "▶ Run",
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

            if run_btn:
                with st.spinner(f"{'Çalışıyor / Running'}: {ex['title']}..."):
                    output, success = run_script(ex["file"], ex["timeout"])
                if success:
                    st.success("✅ " + ("Tamamlandı / Complete" if TR else "Complete"))
                else:
                    st.error("❌ " + ("Hata oluştu / Error occurred" if TR else "Error occurred"))
                st.code(output, language="text")
```

- [ ] **Step 2: Test et**

Streamlit sidebar'da `🔬 Exercises` sekmesini aç, bir script çalıştır, çıktıyı gör.

- [ ] **Step 3: Commit**

```powershell
git add pages/2_🔬_Exercises.py
git commit -m "feat: add Exercises page with in-browser script runner"
```

---

### Task 12: Streamlit Page 3 — 📊 Quiz

**Files:**
- Create: `pages/3_📊_Quiz.py`

- [ ] **Step 1: Dosyayı yaz**

```python
# pages/3_📊_Quiz.py
"""İnteraktif quiz ve değerlendirme / Interactive quiz and evaluation"""
import streamlit as st

st.set_page_config(page_title="Quiz | RAG Assistant", page_icon="📊", layout="centered")

if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

col1, col2 = st.columns([8, 2])
with col1:
    st.title("📊 Quiz")
with col2:
    if st.button("🇹🇷 TR" if st.session_state["lang"] == "EN" else "🇬🇧 EN"):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

QUIZZES = {
    "week1": {
        "title": "Hafta 1 / Week 1" if TR else "Week 1",
        "questions": [
            {
                "q": "RAG kısaltması neyi ifade eder? / What does RAG stand for?",
                "options": ["Random Access Generation", "Retrieval-Augmented Generation", "Rapid AI Generation", "Recursive Augmented Grammar"],
                "answer": 1,
                "explanation": "RAG = Retrieve (Getir) + Augment (Zenginleştir) + Generate (Üret). Bu 3 adım LLM'in daha doğru cevaplar vermesini sağlar."
            },
            {
                "q": "Foundry Local'in en önemli özelliği nedir? / What is Foundry Local's most important feature?",
                "options": ["Bulut tabanlı çalışır", "Sadece GPU ile çalışır", "İnternet bağlantısı gerektirmez (çıkarım için)", "Yalnızca Windows'ta çalışır"],
                "answer": 2,
                "explanation": "Foundry Local modelleri yerel çalıştırır. Çıkarım (inference) için internet bağlantısı gerekmez."
            },
            {
                "q": "RAG'ın doğru adım sırası hangisidir? / Correct order of RAG steps?",
                "options": ["Generate → Retrieve → Augment", "Augment → Generate → Retrieve", "Retrieve → Augment → Generate", "Retrieve → Generate → Augment"],
                "answer": 2,
                "explanation": "Önce ilgili belgeler GETİRİLİR, sonra prompt ZENGİNLEŞTİRİLİR, en son cevap ÜRETİLİR."
            },
            {
                "q": "`if __name__ == '__main__':` ne zaman çalışır? / When does it run?",
                "options": ["Import edildiğinde / When imported", "Doğrudan çalıştırıldığında / When run directly", "Her zaman / Always", "Hiçbir zaman / Never"],
                "answer": 1,
                "explanation": "Bu guard sadece dosya doğrudan çalıştırıldığında aktifleşir. Import edildiğinde çalışmaz."
            },
            {
                "q": "`requirements.txt` ne için kullanılır? / What is requirements.txt for?",
                "options": ["Proje açıklaması / Project description", "Python sürümü / Python version", "Gerekli paketler / Required packages", "Test sonuçları / Test results"],
                "answer": 2,
                "explanation": "`pip install -r requirements.txt` komutu bu dosyayı okuyarak tüm bağımlılıkları kurar."
            },
        ],
        "open_questions": [
            {
                "q": "RAG, doğrudan LLM kullanımından neden daha doğru sonuçlar verir? / Why does RAG give more accurate results?",
                "answer_key": "RAG, LLM'e cevap üretmeden önce gerçek belgelerden alınan bağlam sağlar. LLM kendi eğitim verisine değil, verilen belgelere dayanarak cevap üretir. Bu hallucination'ı azaltır ve cevapların kaynağını belirtmeyi sağlar."
            },
            {
                "q": "Foundry Local'in 1 avantajı ve 1 dezavantajını yaz. / Write 1 advantage and 1 disadvantage of Foundry Local.",
                "answer_key": "Avantaj: İnternet bağlantısı gerektirmez, veri gizliliği sağlar, ücretsizdir. Dezavantaj: İlk kurulumda model indirmesi gerekir (~3GB), bulut modellerine kıyasla yavaştır."
            },
        ]
    },
    "week2": {
        "title": "Hafta 2 / Week 2" if TR else "Week 2",
        "questions": [
            {
                "q": "Cosine similarity değeri kaç ile kaç arasındadır? / Cosine similarity range?",
                "options": ["0 ile 100 / 0 to 100", "-1 ile 1", "0 ile 1", "-∞ ile +∞"],
                "answer": 1,
                "explanation": "Cosine similarity -1 ile 1 arasındadır. 1=aynı yön, 0=dik açı, -1=zıt yön."
            },
            {
                "q": "Cosine similarity 1.0 ise ne anlama gelir? / What does cosine similarity 1.0 mean?",
                "options": ["Tamamen zıt / Completely opposite", "Dik açılı / Perpendicular", "Tamamen aynı yönde / Exactly same direction", "Alakasız / Unrelated"],
                "answer": 2,
                "explanation": "1.0 = vektörler tamamen aynı yönde, yani metinlerin anlamları neredeyse identik."
            },
            {
                "q": "SQLite'ın en büyük avantajı? / SQLite's biggest advantage?",
                "options": ["Çok kullanıcı desteği / Multi-user support", "Ayrı sunucu gerekmez / No separate server needed", "En hızlı veritabanı / Fastest database", "Sadece sayısal veri / Only numerical data"],
                "answer": 1,
                "explanation": "SQLite tek bir .db dosyasında çalışır, kurulum gerektirmez ve Python'a dahildir."
            },
            {
                "q": "RAG'da embedding modeli ne için kullanılır? / What is embedding model used for in RAG?",
                "options": ["Cevap üretmek / Generate answers", "Metin → vektör dönüşümü / Text → vector conversion", "DB sorguları / DB queries", "UI için / For UI"],
                "answer": 1,
                "explanation": "Embedding modeli hem belgeleri hem de soruyu vektöre çevirir. Bu sayede cosine similarity ile arama yapılabilir."
            },
            {
                "q": "System prompt ne işe yarar? / What does a system prompt do?",
                "options": ["Kullanıcı sorusu / User's question", "DB bağlantısı / DB connection", "Modelin davranışını belirler / Defines model behavior", "Model indirmesi / Model download"],
                "answer": 2,
                "explanation": "System prompt, modele rolünü ve nasıl davranacağını söyler. RAG'da 'sadece bağlamı kullan' talimatı buraya yazılır."
            },
        ],
        "open_questions": [
            {
                "q": "Cosine similarity formülünü yaz ve A·B terimini açıkla. / Write cosine similarity formula and explain A·B.",
                "answer_key": "cos(θ) = (A·B) / (|A| × |B|). A·B = nokta çarpım = her pozisyondaki elemanları çarp ve topla: Σ(aᵢ × bᵢ). Payda olan |A|×|B| sonucu -1 ile 1 arasına normalize eder."
            },
            {
                "q": "Embedding neden düz metin aramasından (LIKE '%keyword%') daha iyidir? / Why is embedding better than LIKE search?",
                "answer_key": "LIKE sadece tam kelime eşleştirmesi yapar. 'car' ve 'automobile' eşleşmez. Embedding ise anlamsal benzerliği ölçer — farklı kelimelerle yazılmış aynı anlam bulunabilir."
            },
        ]
    }
}

selected = st.radio(
    "Quiz seç / Select quiz:" if TR else "Select quiz:",
    options=list(QUIZZES.keys()),
    format_func=lambda k: QUIZZES[k]["title"],
    horizontal=True
)

quiz = QUIZZES[selected]
st.header(quiz["title"])

# ── Çoktan seçmeli / Multiple choice ─────────────────────────────────────────
st.subheader("Bölüm A: Çoktan Seçmeli / Section A: Multiple Choice" if TR else "Section A: Multiple Choice")

score = 0
answers = {}
for i, q in enumerate(quiz["questions"]):
    st.markdown(f"**{i+1}. {q['q']}**")
    choice = st.radio(
        "", q["options"], key=f"{selected}_q{i}", index=None,
        label_visibility="collapsed"
    )
    answers[i] = choice

if st.button("✅ Cevapları Kontrol Et / Check Answers" if TR else "✅ Check Answers"):
    for i, q in enumerate(quiz["questions"]):
        correct = q["options"][q["answer"]]
        user = answers.get(i)
        if user == correct:
            st.success(f"**{i+1}.** ✓ Doğru / Correct!")
            score += 1
        else:
            st.error(f"**{i+1}.** ✗ Yanlış / Wrong. Doğru / Correct: **{correct}**")
        with st.expander("💡 " + ("Açıklama / Explanation" if TR else "Explanation")):
            st.info(q["explanation"])

    st.divider()
    st.metric(
        "Çoktan Seçmeli Skor / MC Score" if TR else "MC Score",
        f"{score}/{len(quiz['questions'])}"
    )

# ── Açık uçlu / Open-ended ───────────────────────────────────────────────────
st.divider()
st.subheader("Bölüm B: Açık Uçlu / Section B: Open-Ended" if TR else "Section B: Open-Ended")

for i, oq in enumerate(quiz["open_questions"]):
    st.markdown(f"**{i+1}. {oq['q']}**")
    st.text_area(
        "Cevabınız / Your answer:" if TR else "Your answer:",
        key=f"{selected}_open{i}", height=100
    )
    with st.expander("📖 " + ("Cevap Anahtarı / Answer Key" if TR else "Answer Key")):
        st.success(oq["answer_key"])

st.divider()
if st.button("🔄 " + ("Testi Sıfırla / Reset Quiz" if TR else "Reset Quiz")):
    for key in list(st.session_state.keys()):
        if key.startswith(selected):
            del st.session_state[key]
    st.rerun()
```

- [ ] **Step 2: Test et**

Sidebar'da `📊 Quiz` sekmesini aç, 5 soruyu yanıtla, "Cevapları Kontrol Et" butonuna bas.

- [ ] **Step 3: Commit**

```powershell
git add pages/3_📊_Quiz.py
git commit -m "feat: add interactive Quiz page with TR/EN support and answer keys"
```

---

### Task 13: Answer Keys + README Update

**Files:**
- Create: `tests/answers/week1_answers.md`
- Create: `tests/answers/week2_answers.md`
- Modify: `README.md`

- [ ] **Step 1: Cevap anahtarlarını yaz**

`tests/answers/week1_answers.md` içeriği:
```markdown
# Hafta 1 Quiz — Cevap Anahtarı / Answer Key

## Bölüm A: Çoktan Seçmeli / Multiple Choice
1. **b) Retrieval-Augmented Generation** — RAG'ın açılımı budur.
2. **c) İnternet bağlantısı gerektirmez** — Çıkarım sırasında offline çalışır.
3. **c) Retrieve → Augment → Generate** — Doğru sıralama budur.
4. **b) Doğrudan çalıştırıldığında** — Import edildiğinde çalışmaz.
5. **c) Gerekli paketler** — `pip install -r requirements.txt` ile kurulur.

## Bölüm B: Açık Uçlu / Open-Ended
6. RAG, LLM'e cevap üretmeden önce gerçek belgelerden alınan bağlam sağlar...
7. Avantaj: İnternet gerekmez. Dezavantaj: İlk indirme büyük (~3GB)...
8. `src/` klasörü sorumlulukları ayırır. Her dosya tek bir iş yapar...
9. `greet(123)` → TypeError. Düzeltme: `greet(str(123))` veya `greet("123")`
10. RAG, cevabı gerçek belgelerden üretir, bu yüzden model uyduramaz...
```

`tests/answers/week2_answers.md` içeriği:
```markdown
# Hafta 2 Quiz — Cevap Anahtarı / Answer Key

## Bölüm A: Çoktan Seçmeli / Multiple Choice
1. **b) -1 ile 1** — Cosine açısı bu aralıktadır.
2. **c) Tamamen aynı yönde** — Paralel vektörler = aynı anlam.
3. **b) Ayrı sunucu gerekmez** — SQLite dosya tabanlıdır.
4. **b) Metin → vektör dönüşümü** — Embedding modeli metni vektöre çevirir.
5. **c) Modelin davranışını belirler** — System prompt model rolünü tanımlar.

## Bölüm B: Açık Uçlu / Open-Ended
6. cos(θ) = (A·B)/(|A|×|B|). A·B = Σ(aᵢ×bᵢ)...
7. LIKE sadece tam kelime bulur. Embedding anlam benzerliğini ölçer...
8. `python_basics.txt` kaynağındaki tüm chunk'ları sıralı getirir...
9. Sistem promptu ekle: `{"role": "system", "content": "..."}`...
10. Az boyutlu vektörler az anlam taşır. Binlerce boyut = zengin anlam temsili...
```

- [ ] **Step 2: README'yi güncelle**

`README.md` dosyasına şu bölümü ekle (mevcut içeriğin sonuna):

```markdown
## 📚 Phase 1: Foundational Learning Materials

### Exercise Scripts (run independently)
```bash
# Week 1
python exercises/week1/01_hello_foundry.py     # First LLM call
python exercises/week1/02_rag_roleplay.py      # Simulate RAG manually
python exercises/week1/03_project_structure.py # Project structure

# Week 2  
python exercises/week2/01_embedding_demo.py    # Embedding similarity matrix
python exercises/week2/02_cosine_similarity.py # Formula from scratch
python exercises/week2/03_sqlite_sandbox.py    # SQLite practice
python exercises/week2/04_prompt_engineering.py # 3 prompt strategies
```

### Streamlit Learning Pages
| Page | Description |
|------|-------------|
| 📖 Learn | Interactive TR/EN learning module for Weeks 1-2 |
| 🔬 Exercises | Run exercise scripts from the browser |
| 📊 Quiz | 10 questions/week with instant feedback |

### Handbook & Quizzes
- `handbook/week1_rag_foundations.md` — Week 1 student guide (TR+EN)
- `handbook/week2_embeddings_sqlite.md` — Week 2 student guide (TR+EN)
- `handbook/glossary.md` — 30+ terms TR/EN
- `tests/week1_quiz.md` + `tests/week2_quiz.md` — Printable quizzes
- `tests/answers/` — Answer keys with explanations
```

- [ ] **Step 3: Final commit ve push**

```powershell
git add tests/answers/ README.md
git commit -m "docs: add answer keys and update README with Phase 1 materials"
git push origin master
```

---

## Self-Review

**Spec coverage check:**
- [x] 7 exercise scripts (Tasks 2-7)
- [x] Streamlit Learn page with TR/EN toggle (Task 10)
- [x] Streamlit Exercises page with script runner (Task 11)
- [x] Streamlit Quiz page with scoring (Task 12)
- [x] Handbook: week1, week2, glossary (Task 8)
- [x] Quiz files + answer keys (Tasks 9, 13)
- [x] README update (Task 13)
- [x] Bilingual TR/EN throughout

**Placeholder scan:** Temiz — tüm adımlarda gerçek kod var.

**Type consistency:** `emb_client`, `chat_client` — exercises kendi client'larını oluşturuyor, pages bağımsız. Tutarlı.
