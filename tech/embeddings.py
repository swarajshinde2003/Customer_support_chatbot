"""
Shared embedding factory.
Both ingestion (ingest_pinecone.py) and runtime (load_vector.py) must use the
same model so vector dimensions stay consistent with the Pinecone index.
"""
from functools import lru_cache
from langchain_huggingface import HuggingFaceEmbeddings
from tech.config import EMBEDDING_MODEL


@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:
    """Return a cached HuggingFaceEmbeddings instance."""
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
