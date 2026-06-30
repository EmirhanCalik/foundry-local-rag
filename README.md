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

## Team

Built during Microsoft Summer School 2026.
