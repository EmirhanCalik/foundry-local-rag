# Phase 1 Design — Foundational Learning Platform
**Date:** 2026-07-01  
**Project:** Local RAG AI Assistant with Microsoft Foundry Local  
**Scope:** Week 1–2 educational materials, exercises, and interactive learning module

---

## Overview

Phase 1 transforms the existing RAG chatbot project into a **complete foundational learning platform** for beginner-to-intermediate CS students. The one-month summer school plan requires not just a working application, but also educational scaffolding so students understand every component they built.

**Target audience:** CS students who know Python but are new to AI/ML  
**Language:** Bilingual — TR/EN toggle in Streamlit, Turkish comments in Python scripts  
**Goal:** When someone reviews this project, they immediately see both *what was built* and *that the builder understands it deeply*

---

## Architecture

```
foundry-local-rag/
├── app.py                          # Main RAG chatbot (existing)
├── main.py                         # CLI interface (existing)
├── src/                            # Core pipeline (existing)
├── docs/                           # Knowledge base docs (existing)
│
├── exercises/                      # NEW: standalone learning scripts
│   ├── week1/
│   │   ├── 01_hello_foundry.py
│   │   ├── 02_rag_roleplay.py
│   │   └── 03_project_structure.py
│   └── week2/
│       ├── 01_embedding_demo.py
│       ├── 02_cosine_similarity.py
│       ├── 03_sqlite_sandbox.py
│       └── 04_prompt_engineering.py
│
├── handbook/                       # NEW: student handbook (TR+EN markdown)
│   ├── week1_rag_foundations.md
│   ├── week2_embeddings_sqlite.md
│   └── glossary.md
│
├── tests/                          # NEW: quizzes + answer keys
│   ├── week1_quiz.md
│   ├── week2_quiz.md
│   └── answers/
│       ├── week1_answers.md
│       └── week2_answers.md
│
└── pages/                          # NEW: Streamlit multi-page app
    ├── 1_📖_Learn.py
    ├── 2_🔬_Exercises.py
    └── 3_📊_Quiz.py
```

---

## Component 1: Exercise Scripts (7 files)

Each script is **self-contained**, runs without the main app, and produces visible output. Turkish comments explain every step. Each script ends with a `# GÖREV (TASK)` section prompting the student to extend it.

| File | Concept | Expected Output |
|------|---------|----------------|
| `week1/01_hello_foundry.py` | Foundry Local bağlantısı, ilk model çağrısı | LLM'den gelen metin cevabı |
| `week1/02_rag_roleplay.py` | RAG akışını elle simüle etme | Retrieve→Augment→Generate adımları terminalde |
| `week1/03_project_structure.py` | Python modül yapısı, import sistemi | Proje ağacı + örnek modül demosu |
| `week2/01_embedding_demo.py` | 5 cümleyi embed et, benzerlik matrisi | Tablo + en benzer çift |
| `week2/02_cosine_similarity.py` | Formülü sıfırdan uygula, numpy ile doğrula | Matematiksel adımlar + karşılaştırma |
| `week2/03_sqlite_sandbox.py` | DB oluştur, chunk ekle, sorgula | SQL sorguları ve sonuçları |
| `week2/04_prompt_engineering.py` | Aynı soruya 3 farklı prompt dene | Yan yana cevap karşılaştırması |

---

## Component 2: Streamlit Pages (3 pages)

`app.py` mevcut RAG chatbot olarak kalır. Yeni `pages/` klasörü Streamlit'in multi-page sistemini kullanır — sidebar'da otomatik görünür.

### Page 1: `📖 Learn`
- TR/EN dil toggle butonu (session_state ile saklanır)
- Hafta 1 ve Hafta 2 için ayrı tabs
- Her tab: Kavram açıklaması → Mimari diyagram (ASCII) → Canlı demo → Alıştırma sorusu
- Haftaların içerikleri: RAG, Foundry Local, Embeddings, Cosine Similarity, SQLite, Prompt Engineering

### Page 2: `🔬 Exercises`
- Her exercise script için bir expandable card
- "Çalıştır" butonu → subprocess ile scripti çalıştırır, çıktıyı st.code() ile gösterir
- Beklenen çıktıyı gösterir, öğrenci kendi çıktısını karşılaştırabilir
- "Kodu Gör" butonu → script içeriğini syntax-highlighted gösterir

### Page 3: `📊 Quiz`
- Hafta 1: 10 soru (5 çoktan seçmeli + 5 açık uçlu)
- Hafta 2: 10 soru (5 çoktan seçmeli + 5 açık uçlu)
- Çoktan seçmeli → anında değerlendirme + açıklama
- Açık uçlu → cevap anahtarı toggle butonu
- Puan gösterimi + "Tekrar Dene" butonu

---

## Component 3: Handbook (3 files)

Markdown formatında, her bölüm TR ve EN yan yana. PDF'e dönüştürülebilir format.

### `week1_rag_foundations.md`
- RAG nedir / What is RAG
- Foundry Local nedir / What is Foundry Local
- Python proje yapısı / Python Project Structure
- Hands-on: Hello Foundry kurulum adımları
- Egzersiz soruları

### `week2_embeddings_sqlite.md`
- Embedding nedir / What is an Embedding
- Cosine Similarity matematiği / Cosine Similarity Math
- SQLite neden / Why SQLite
- Prompt Engineering temelleri / Prompt Engineering Basics
- Egzersiz soruları

### `glossary.md`
- 30+ terim, TR/EN karşılıklı
- RAG, Embedding, Vector, Cosine Similarity, LLM, Inference, Token, Chunk, Context Window...

---

## Component 4: Quiz + Answer Keys

### Week 1 Quiz (10 soru)
**Çoktan seçmeli (5):** RAG adımları, Foundry Local özellikleri, Python modül sistemi  
**Açık uçlu (5):** "RAG neden LLM'den daha doğru cevap verir?", "Foundry Local'in avantajları neler?"

### Week 2 Quiz (10 soru)
**Çoktan seçmeli (5):** Cosine similarity aralığı, SQLite avantajları, embedding modeli seçimi  
**Açık uçlu (5):** "Cosine similarity 1 ne anlama gelir?", "Neden embeddings sayısal vektörlerdir?"

### Answer Keys
Her cevap için: doğru cevap + neden bu cevap + ilgili kavram referansı

---

## Error Handling

- Exercise scriptleri Foundry Local bağlantısı gerektirenlerde `try/except` ile net hata mesajı
- Streamlit Exercise sayfası subprocess timeout (30s) ile scriptleri çalıştırır
- Quiz sayfası açık uçlu sorular için cevap anahtarı saklı, butona basılınca açılır

---

## Success Criteria

1. Her exercise script `python exercises/week1/01_hello_foundry.py` gibi bağımsız çalışır
2. Streamlit'te sidebar'da 4 sayfa görünür (RAG Chatbot + 3 yeni sayfa)
3. TR/EN toggle çalışır, sayfa yenilenmeden dil değişir
4. Quiz puanı doğru hesaplanır
5. Proje README'si Phase 1 materyallerini belgeler
