# 📄 LocalDocs RAG Assistant

LocalDocs RAG Assistant is a full-stack application that allows you to upload local documents (PDFs) and ask questions using a Retrieval-Augmented Generation (RAG) pipeline powered by LLMs (via Groq Cloud). It integrates document processing, vector embeddings, and conversational AI to provide precise answers from your documents.

---

## Features

- Upload multiple PDFs and automatically process them.
- Documents are split into chunks and embedded using Chroma vector store.
- Ask natural language questions and get answers based on uploaded content.
- Backend: FastAPI + LangChain + Groq LLM API.
- Frontend: Streamlit for interactive and intuitive user interface.
- Fully containerized with Docker + Docker Compose.
- Persistent vector store for long-term storage of embeddings.

---

## Tech Stack

- **Backend:** FastAPI, LangChain, Chroma, HuggingFace embeddings, Groq LLM API
- **Frontend:** Streamlit
- **Containerization:** Docker, Docker Compose
- **Environment Management:** UV

---

## Installation

1. **Clone the repository:**
```bash
git clone https://github.com/your-username/localdocs-rag-assistant.git
cd localdocs-rag-assistant



Set up environment variables:
Create a .env file in the root directory:

GROQ_API_KEY=your_groq_api_key
BACKEND_URL=http://backend:8000


docker-compose up --build



localdocs-rag-assistant/
│
├─ backend/                # FastAPI backend
│  ├─ main.py
│  ├─ services/
│  │  └─ rag_pipeline.py
│
├─ frontend/               # Streamlit frontend
│  └─ app.py
│
├─ pyproject.toml          # UV dependencies
├─ uv.lock                 # UV lockfile
├─ docker-compose.yaml
├─ Dockerfile.backend
├─ Dockerfile.frontend
└─ .env
