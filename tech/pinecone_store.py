"""
Pinecone helpers: index creation and vectorstore loading.
Used by both the ingestion script and the runtime query workflow.
"""
from functools import lru_cache

from pinecone import Pinecone, ServerlessSpec
from langchain_pinecone import PineconeVectorStore

from tech.config import (
    PINECONE_API_KEY,
    PINECONE_INDEX_NAME,
    PINECONE_CLOUD,
    PINECONE_REGION,
    PINECONE_METRIC,
    PINECONE_DIMENSION,
    PINECONE_NAMESPACE,
)
from tech.embeddings import get_embeddings


def get_pinecone_client() -> Pinecone:
    """Return an authenticated Pinecone client."""
    return Pinecone(api_key=PINECONE_API_KEY)


def ensure_index_exists() -> None:
    """Create the Pinecone index if it does not already exist."""
    pc = get_pinecone_client()
    try:
        pc.describe_index(PINECONE_INDEX_NAME)
        print(f"[pinecone] Index already exists: {PINECONE_INDEX_NAME}")
    except Exception:
        print(f"[pinecone] Creating index: {PINECONE_INDEX_NAME} ...")
        pc.create_index(
            name=PINECONE_INDEX_NAME,
            dimension=PINECONE_DIMENSION,
            metric=PINECONE_METRIC,
            spec=ServerlessSpec(cloud=PINECONE_CLOUD, region=PINECONE_REGION),
        )
        print(f"[pinecone] Index created: {PINECONE_INDEX_NAME}")


@lru_cache(maxsize=1)
def load_vectorstore() -> PineconeVectorStore:
    """Return a cached PineconeVectorStore connected to the existing index."""
    embeddings = get_embeddings()
    return PineconeVectorStore(
        index_name=PINECONE_INDEX_NAME,
        embedding=embeddings,
        namespace=PINECONE_NAMESPACE,
        text_key="text",
    )
