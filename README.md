# Neon Newton - Python RAG System

> 🤖 **Retrieval-Augmented Generation** - A Python-based document Q&A system using embeddings and vector search.

## 📋 Overview

Neon Newton is a RAG (Retrieval-Augmented Generation) system for document-based Q&A. It processes documents, creates embeddings, and uses semantic search to provide context-aware answers.

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | Python 3.10+ |
| Embeddings | OpenAI / Sentence Transformers |
| Vector DB | ChromaDB / Qdrant |
| LLM | OpenAI GPT / Ollama |

---

## 📁 Project Structure

```
neon-newton/
├── src/
│   ├── embeddings.py     # Embedding generation
│   ├── retriever.py      # Vector search
│   ├── generator.py      # LLM integration
│   └── pipeline.py       # Full RAG pipeline
├── documents/            # Input documents
├── requirements.txt      # Dependencies
├── docker-compose.yml    # Container setup
└── README.md
```

---

## 🚀 Getting Started

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows

# Install dependencies
pip install -r requirements.txt

# Run with Docker
docker-compose up -d
```

---

## 📄 License
MIT
