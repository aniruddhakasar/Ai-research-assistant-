# AI Research Assistant

An end-to-end intelligent research assistant that ingests PDFs, web articles, and voice queries, then delivers cited answers with auto-generated summary reports using LangChain, LangGraph, and RAG.

## Features

- **Multi-Document Ingestion**: PDF, URL, and image support with automatic classification
- **Hybrid Retrieval**: Dense vectors (FAISS) + sparse (BM25) + cross-encoder reranking
- **Agentic Loop**: Self-correcting LangGraph state machine with retry logic
- **Conversational Memory**: Persistent chat history with follow-up context
- **Source Citations**: Automatic citation tracking and confidence scoring
- **Analytics Dashboard**: Topic clustering, query analytics, usage heatmaps
- **PDF Reports**: Auto-generated summary reports with knowledge gap analysis
- **Voice Input**: Speech-to-text via Whisper integration

## Technology Stack

- **Framework**: LangChain, LangGraph
- **Vector DB**: FAISS (local)
- **Retrieval**: Hybrid (dense + BM25)
- **Reranker**: cross-encoder/ms-marco-MiniLM
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **LLM**: Anthropic Claude + Ollama fallback
- **Backend**: FastAPI
- **Frontend**: Streamlit
- **Database**: SQLite + FAISS
- **Vision**: LLaVA / PaddleOCR

## Project Structure

```
research-assistant/
├── config/                  # Configuration and logging
├── data/                    # Data storage (FAISS, SQLite, raw documents)
├── src/
│   ├── ingestion/          # Document loading, chunking, embedding
│   ├── retrieval/          # Dense, sparse, ensemble, reranking
│   ├── agent/              # LangGraph state machine and nodes
│   ├── generation/         # LangChain chain, memory, prompts, parsing
│   ├── api/                # FastAPI endpoints
│   ├── ui/                 # Streamlit frontend
│   └── analytics/          # Logging, clustering, reporting
├── tests/                  # Unit, integration, evaluation tests
└── notebooks/              # Jupyter notebooks for experiments
```

## Quick Start

### Installation

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Ingestion

```bash
python src/ingestion/ingest.py --path ./docs
```

### Query

```bash
python src/generation/query.py --question "What is RAG?"
```

### Web UI

```bash
streamlit run src/ui/app.py
```

### API Server

```bash
uvicorn src.api.main:app --reload
```

## Documentation

- See [docs/](docs/) for detailed architecture and API documentation
- See [Project Plan](PROJECT_PLAN.md) for phases and timeline

## License

MIT
# Ai-research-assistant-
# Ai-research-assistant-
