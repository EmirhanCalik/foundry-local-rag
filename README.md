# Local RAG AI Assistant with Microsoft Foundry Local

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Foundry Local](https://img.shields.io/badge/Microsoft-Foundry%20Local-0078D4?logo=microsoft&logoColor=white)](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![SQLite](https://img.shields.io/badge/Vector%20Store-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Offline](https://img.shields.io/badge/Runs-100%25%20Offline-success)](#)

A fully offline Q&A chatbot built with the RAG (Retrieval-Augmented Generation) pattern, powered by Microsoft Foundry Local. **No API keys, no cloud calls, no internet connection** after the initial model download — every embedding and every token is generated on your own machine.

![The assistant answering a question from the local knowledge base](assets/screenshot.png)

Every answer names the documents it came from, and the retrieved chunks stay inspectable with their similarity scores:

![Retrieved chunks with similarity scores](assets/sources.png)

```bash
git clone https://github.com/EmirhanCalik/foundry-local-rag.git
cd foundry-local-rag && pip install -r requirements.txt
streamlit run app.py
```

**What makes it different from a tutorial RAG:**

- **LLM-driven intent routing** — a dedicated small model decides per message whether it is small talk or a real knowledge-base question, so greetings do not trigger a pointless document search.
- **Cross-lingual retrieval** — ask in Turkish about an English document and the right passages are still found, because the embedding model shares one vector space across languages. (See the known limitation below: retrieval crosses languages, the answer usually does not.)
- **Graceful degradation** — if the router model fails to load, messages fall through to the full RAG path instead of erroring out.
- **Fully reproducible** — 16 standalone exercise scripts, a bilingual handbook and a test/evaluation dashboard ship with the project.

This repository also implements the full **"One-Month Project Plan: Local RAG AI Assistant with Microsoft Foundry Local"** — a 3-phase, 6-week curriculum. All phases are complete; see [Project Status](#project-status).

## Architecture

```
User Question
     │
     ▼
Embedding Model (Foundry Local: qwen3-embedding-0.6b)
     │  Convert question to vector
     ▼
SQLite Vector Search
     │  Find top-5 similar document chunks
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
| Chitchat Model | Qwen3-1.7B |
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
├── app.py                    # Streamlit web UI (RAG Chatbot)
├── main.py                   # CLI entry point
├── requirements.txt          # Python dependencies
├── docs/                     # Knowledge base documents (.txt files)
│   ├── project_report_template.md
│   └── presentation_guide.md
├── src/
│   ├── database.py           # SQLite operations
│   ├── ingest.py             # Document chunking & embedding
│   ├── retrieval.py          # Cosine similarity search
│   ├── llm.py                # Foundry Local LLM integration
│   └── foundry_client.py     # Foundry SDK wrapper
├── exercises/                # 16 standalone learning scripts
│   ├── week1/  (3 scripts)   # RAG & Foundry Local
│   ├── week2/  (4 scripts)   # Embedding & SQLite
│   ├── week3/  (3 scripts)   # Ingest & Retrieval
│   ├── week4/  (3 scripts)   # LLM & RAG Pipeline
│   ├── week5/  (2 scripts)   # Testing & Evaluation
│   └── week6/  (1 script)    # Documentation & Checklist
├── handbook/                 # Bilingual TR/EN reference guides
│   ├── week1_rag_foundations.md
│   ├── week2_embeddings_sqlite.md
│   ├── week3_ingestion_retrieval.md
│   ├── week4_llm_integration.md
│   ├── week5_testing_evaluation.md
│   ├── week6_documentation.md
│   └── glossary.md           # 35+ terms with TR/EN definitions
├── pages/                    # Streamlit multi-page app
│   ├── 0_Home.py             # Curriculum overview
│   ├── 1_Learn.py            # Interactive learning (Weeks 1-6)
│   ├── 2_Exercises.py        # Run scripts from browser
│   ├── 3_Quiz.py             # 38 questions with instant feedback
│   └── 4_Evaluation.py       # Project status & test dashboard
├── tests/                    # Quiz files and answer keys
│   ├── week1_quiz.md .. week6_quiz.md
│   └── answers/
│       └── week1_answers.md .. week6_answers.md
├── knowledge_base.db         # Auto-generated (main app)
└── rag_pipeline_demo.db      # Auto-generated (Week 4 exercise)
```

## How RAG Works in This Project

1. **Route**: Each message is first sent to a small `qwen3-1.7b` chitchat model, which decides — on its own, no keyword matching — whether it's casual small talk (e.g. "selam", "how are you") or a real knowledge-base question. Casual messages get a natural reply immediately, in whichever language the user wrote in. If the chitchat model fails to load (or gets stuck mid-thought), this step is skipped and the message falls through to RAG as before.

2. **Ingest**: Documents in `docs/` are split into paragraphs and embedded using `qwen3-embedding-0.6b` via Foundry Local. Embeddings are stored in SQLite.

3. **Retrieve**: When a user asks a real question, it's embedded and compared to all stored embeddings using cosine similarity. The top-5 most similar chunks are selected (a wider net than top-3, since cross-lingual queries score lower and less predictably than same-language ones).

4. **Generate**: The retrieved chunks + question are sent to `phi-3.5-mini` running locally. The model generates an answer grounded in the retrieved context, and is instructed to reply in the language of the question.

## Known limitation: answer language

The system prompt asks the model to answer in the language the question was written in. In practice `phi-3.5-mini` (3.8B) mostly ignores that instruction when the retrieved context is English: over five Turkish questions, four came back in English and one in Turkish.

Retrieval itself is unaffected — a Turkish question reliably finds the right English passages, which is the part the embedding model is responsible for. The gap is in generation, and it is a capacity limit of a 3.8B model rather than a bug in the pipeline. Swapping `CHAT_MODEL_ALIAS` in `src/foundry_client.py` for a larger multilingual model (for example `qwen3-4b`) is the fix; it costs more memory and latency, which is the trade this project deliberately does not make by default.

---

## Summer School Curriculum

This repository is the complete project for the Microsoft Summer School 2026 Local RAG AI Assistant program (6 weeks).

### Project Status

| Phase | Weeks | Focus | Key Deliverables | Status |
|-------|-------|-------|-------------------|--------|
| **Phase 1** — Foundational Learning | Week 1 | RAG concept & Foundry Local setup | `exercises/week1/`, `handbook/week1_rag_foundations.md`, project skeleton (`main.py`) | ✅ Complete |
| | Week 2 | Embeddings, vector search, SQLite, prompt engineering | `exercises/week2/`, `handbook/week2_embeddings_sqlite.md`, SQLite schema (`src/database.py`) | ✅ Complete |
| **Phase 2** — Project Implementation | Week 3 | Data ingestion & retrieval pipeline | `src/ingest.py`, `src/retrieval.py`, `exercises/week3/`, populated `knowledge_base.db` | ✅ Complete |
| | Week 4 | LLM integration & app assembly | `src/llm.py`, `src/foundry_client.py`, CLI (`main.py`) + Streamlit UI (`app.py`), source citations | ✅ Complete |
| **Phase 3** — Testing, Evaluation & Documentation | Week 5 | Functional & performance testing | `exercises/week5/`, `pages/4_📋_Evaluation.py`, unit tests (`tests/test_llm_chitchat.py`) | ✅ Complete |
| | Week 6 | Documentation & final presentation | This README, `docs/project_report_template.md`, `docs/presentation_guide.md`, `handbook/`, quizzes | ✅ Complete |

### Phase 1 — Foundational Learning (Weeks 1-2)

**Week 1: RAG Concept & Local AI Setup**

```bash
python exercises/week1/01_hello_foundry.py      # First LLM call with Foundry Local
python exercises/week1/02_rag_roleplay.py       # Simulate RAG manually (no LLM)
python exercises/week1/03_project_structure.py  # Explore Python project layout
```

**Week 2: Embeddings, SQLite & Prompt Engineering**

```bash
python exercises/week2/01_embedding_demo.py     # Embedding similarity matrix
python exercises/week2/02_cosine_similarity.py  # Cosine similarity from scratch
python exercises/week2/03_sqlite_sandbox.py     # SQLite database practice
python exercises/week2/04_prompt_engineering.py # 3 prompt strategies compared
```

### Phase 2 — Project Implementation (Weeks 3-4)

**Week 3: Data Ingestion & Retrieval Pipeline**

```bash
python exercises/week3/01_document_chunker.py   # 3 chunking strategies compared
python exercises/week3/02_embed_and_store.py    # Embed chunks, store in SQLite
python exercises/week3/03_retrieval_function.py # Cosine similarity retrieval
```

**Week 4: LLM Integration & Application Assembly**

```bash
python exercises/week4/01_llm_warmup.py         # phi-3.5-mini, 3 system prompts
python exercises/week4/02_rag_pipeline.py       # Full Chunk→Embed→Store→Retrieve→Generate
python exercises/week4/03_cli_chatbot.py        # CLI chatbot with source citation
```

### Phase 3 — Testing, Evaluation & Documentation (Weeks 5-6)

**Week 5: System Testing & Evaluation**

```bash
python exercises/week5/01_functional_test.py    # 5 answerable + 3 unanswerable + edge cases
python exercises/week5/02_performance_test.py   # Measure embed/search/generate timing
```

**Week 6: Documentation & Final Presentation**

```bash
python exercises/week6/01_project_checklist.py  # Verify all project components (~2s, no Foundry)
```

> **Windows tip:** Set `PYTHONIOENCODING=utf-8` in your terminal for correct output encoding.

### Streamlit Learning Pages

Start the app with `streamlit run app.py` and use the sidebar to navigate:

| Page | Description |
|------|-------------|
| 🤖 RAG Assistant | Main chatbot (default) |
| 📖 Learn | Interactive TR/EN learning module for Weeks 1-6 |
| 🔬 Exercises | Run all 16 exercise scripts directly from the browser |
| 📊 Quiz | 38 questions (5 MC + 2 open-ended per week), instant feedback |
| 📋 Evaluation | Project status checklist, functional test, performance dashboard |

### Student Handbook

Bilingual (TR/EN) reference guides in `handbook/`:

- `week1_rag_foundations.md` — RAG, Foundry Local, Python project structure
- `week2_embeddings_sqlite.md` — Embeddings, Cosine Similarity, SQLite, Prompt Engineering
- `week3_ingestion_retrieval.md` — Chunking, Ingest pipeline, Retrieval function
- `week4_llm_integration.md` — LLM integration, Chat API, full pipeline
- `week5_testing_evaluation.md` — Functional testing, performance measurement, debugging
- `week6_documentation.md` — Project report, README, presentation guide
- `glossary.md` — 35+ terms with TR/EN definitions

### Quizzes & Answer Keys

Printable assessments in `tests/`:

- `weekN_quiz.md` (N=1..6) — 5 MC + 2 open-ended questions each
- `tests/answers/weekN_answers.md` — Answer keys with explanations and rubrics

### Project Documentation Templates

- `docs/project_report_template.md` — 8-section report template (fill in the blanks)
- `docs/presentation_guide.md` — 5-minute presentation script with timing

---

## Team

Built during Microsoft Summer School 2026.

---

## License

[MIT](LICENSE) © Emirhan Çalık
