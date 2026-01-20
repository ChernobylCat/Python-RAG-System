# Python-RAG-System

> **Neon Newton** - Retrieval-Augmented Generation system using LangChain, Weaviate, and FastAPI.

---

**Python-RAG-System** (Neon Newton) is a document Q&A platform that uses vector search to provide context-aware answers. It features a FastAPI backend and uses Weaviate for efficient similarity search.

## 🛠 Tech Stack

- **Framework**     : FastAPI (Python 3.10+)
- **Orchestration** : LangChain + LangGraph
- **Vector DB**     : Weaviate
- **LLM**           : OpenAI / Ollama integration

## 🏗 Architecture

- **Ingestion**  : Document loading (PDF/Text) -> Chunking -> Embedding.
- **Retrieval**  : Semantic search via Weaviate.
- **Generation** : LLM response synthesis based on retrieved context.

## 🚀 Getting Started

```bash
# Setup Env
python -m venv venv
source venv/bin/activate

# Install
pip install -r requirements.txt

# Run API
uvicorn src.main:app --reload
```

## 📄 License
MIT
