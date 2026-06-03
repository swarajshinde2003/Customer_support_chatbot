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


class Vectors:
    def __init__(self, chunk):
        self.chunk = chunk

    def embed(self) -> PineconeVectorStore:
        """Upsert document chunks into Pinecone and return the vector store."""
        pc = Pinecone(api_key=PINECONE_API_KEY)
        try:
            pc.describe_index(PINECONE_INDEX_NAME)
        except Exception:
            print(f"[create_vector] Creating Pinecone index: {PINECONE_INDEX_NAME}")
            pc.create_index(
                name=PINECONE_INDEX_NAME,
                dimension=PINECONE_DIMENSION,
                metric=PINECONE_METRIC,
                spec=ServerlessSpec(cloud=PINECONE_CLOUD, region=PINECONE_REGION),
            )

        embeddings = get_embeddings()
        vectorstore = PineconeVectorStore.from_documents(
            documents=self.chunk,
            embedding=embeddings,
            index_name=PINECONE_INDEX_NAME,
            namespace=PINECONE_NAMESPACE,
        )
        return vectorstore

    