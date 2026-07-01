# Local RAG AI Assistant with Microsoft Foundry Local

A fully offline Q&A chatbot built with the RAG (Retrieval-Augmented Generation) pattern, powered by Microsoft Foundry Local. No internet connection required after initial model download.

## Architecture

```
User Question
     │
     ▼
Embedding Model (Foundry Local: qwen3-embedding-0.6b)
     │  Convert question to vector
     ▼
SQLite Vector Search
     │  Find top-3 similar document chunks
     ▼
LLM (Foundry Local: phi-3.5-mini)
     │  Generate answer using retrieved context
     ▼
Answer with Sources
```

## Technologies

| Component | Technology |
|-----------|-----------|
| Local LLM Runtime | Microsoft Foundry Local |
| Chat Model | Phi-3.5 Mini (3.8B) |
| Embedding Model | Qwen3-Embedding-0.6b |
| Vector Storage | SQLite |
| Web UI | Streamlit |
| Language | Python 3.11+ |

## Setup

### 1. Install Foundry Local

**Windows:**
```
winget install Microsoft.FoundryLocal
```

**macOS:**
```
brew install microsoft/foundry-local/foundry-local
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

## Running the App

### Web UI (Streamlit) - Recommended

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

### Command Line Interface

```bash
python main.py
```

## Adding Your Own Documents

1. Place `.txt` files in the `docs/` folder
2. Run the app and click **Re-ingest Documents** in the sidebar (or restart `main.py`)
3. Your documents are now searchable

## Project Structure

```
├── app.py              # Streamlit web UI
├── main.py             # CLI entry point
├── requirements.txt    # Python dependencies
├── docs/               # Knowledge base documents (.txt files)
├── src/
│   ├── database.py     # SQLite operations
│   ├── ingest.py       # Document chunking & embedding
│   ├── retrieval.py    # Cosine similarity search
│   └── llm.py          # Foundry Local LLM integration
└── knowledge_base.db   # Auto-generated SQLite database
```

## How RAG Works in This Project

1. **Ingest**: Documents in `docs/` are split into paragraphs and embedded using `qwen3-embedding-0.6b` via Foundry Local. Embeddings are stored in SQLite.

2. **Retrieve**: When a user asks a question, the question is embedded and compared to all stored embeddings using cosine similarity. The top-3 most similar chunks are selected.

3. **Generate**: The retrieved chunks + question are sent to `phi-3.5-mini` running locally. The model generates an answer grounded in the retrieved context.

## 📚 Phase 1: Foundational Learning Materials

This project includes a complete learning platform for the Microsoft Summer School curriculum.

### Exercise Scripts (run standalone)

```bash
# Week 1 — RAG & Foundry Local
python exercises/week1/01_hello_foundry.py      # First LLM call with Foundry Local
python exercises/week1/02_rag_roleplay.py       # Simulate RAG manually (no LLM)
python exercises/week1/03_project_structure.py  # Explore Python project layout

# Week 2 — Embeddings, SQLite, Prompt Engineering
python exercises/week2/01_embedding_demo.py     # Embedding similarity matrix
python exercises/week2/02_cosine_similarity.py  # Cosine similarity from scratch
python exercises/week2/03_sqlite_sandbox.py     # SQLite database practice
python exercises/week2/04_prompt_engineering.py # 3 prompt strategies compared
```

> **Windows tip:** Set `PYTHONIOENCODING=utf-8` in your terminal for correct output encoding.

### Streamlit Learning Pages

Start the app with `streamlit run app.py` and use the sidebar to navigate:

| Page | Description |
|------|-------------|
| 🤖 RAG Assistant | Main chatbot (default) |
| 📖 Learn | Interactive TR/EN learning module for Weeks 1–2 |
| 🔬 Exercises | Run exercise scripts directly from the browser |
| 📊 Quiz | 5 MC + 2 open-ended questions per week, instant feedback |

### Student Handbook

Bilingual (TR/EN) reference guides in `handbook/`:

- `week1_rag_foundations.md` — RAG, Foundry Local, Python project structure
- `week2_embeddings_sqlite.md` — Embeddings, Cosine Similarity, SQLite, Prompt Engineering
- `glossary.md` — 35+ terms with TR/EN definitions

### Quizzes & Answer Keys

Printable assessments in `tests/`:

- `week1_quiz.md` / `week2_quiz.md` — 5 MC + 5 open-ended questions each
- `tests/answers/week1_answers.md` / `week2_answers.md` — Answer keys with explanations

---

## Team

Built during Microsoft Summer School 2026.
