"""
Central configuration module.
Loads .env once and exposes typed settings used across the project.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# ── Project root (one level above tech/) ────────────────────────────────────────
ROOT_DIR = Path(__file__).resolve().parent.parent

# ── LLM ─────────────────────────────────────────────────────────────────────────
OLLAMA_API_KEY: str = os.getenv("OLLAMA_API_KEY", "")
LLM_BASE_URL: str = os.getenv("LLM_BASE_URL", "https://ollama.com/v1")
LLM_MODEL: str = os.getenv("LLM_MODEL", "gpt-oss:120b")
LLM_TEMPERATURE: float = float(os.getenv("LLM_TEMPERATURE", "0.2"))

# ── Data ─────────────────────────────────────────────────────────────────────────
PDF_PATH: str = os.getenv(
    "PDF_PATH", str(ROOT_DIR / "data" / "Farmer_Support_QA.pdf")
)

# ── Embeddings ───────────────────────────────────────────────────────────────────
EMBEDDING_MODEL: str = os.getenv(
    "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
)

# ── Pinecone ─────────────────────────────────────────────────────────────────────
PINECONE_API_KEY: str = os.getenv("PINECONE_API_KEY", "")
PINECONE_INDEX_NAME: str = os.getenv("PINECONE_INDEX_NAME", "customer-support-chatbot")
PINECONE_CLOUD: str = os.getenv("PINECONE_CLOUD", "aws")
PINECONE_REGION: str = os.getenv("PINECONE_REGION", "us-east-1")
PINECONE_NAMESPACE: str = os.getenv("PINECONE_NAMESPACE", "farmer-support-v1")
PINECONE_METRIC: str = os.getenv("PINECONE_METRIC", "cosine")
PINECONE_DIMENSION: int = int(os.getenv("PINECONE_DIMENSION", "384"))

# ── Retrieval ────────────────────────────────────────────────────────────────────
RETRIEVER_K: int = int(os.getenv("RETRIEVER_K", "3"))

# ── LangSmith – LangChain reads LANGCHAIN_* env vars automatically ───────────────
# Ensure they are present at import time so tracing is enabled before chains are built.
LANGCHAIN_PROJECT: str = os.getenv("LANGCHAIN_PROJECT", "customer-support-chatbot")

# ── Streamlit → FastAPI URL ──────────────────────────────────────────────────────
API_URL: str = os.getenv("API_URL", "http://127.0.0.1:8000/ask")
