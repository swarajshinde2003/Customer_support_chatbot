from langchain_pinecone import PineconeVectorStore

from tech.config import PINECONE_INDEX_NAME, PINECONE_NAMESPACE
from tech.embeddings import get_embeddings


class Embeds:
    def load_vec(self) -> PineconeVectorStore:
        """Return a PineconeVectorStore connected to the existing index."""
        embeddings = get_embeddings()
        return PineconeVectorStore(
            index_name=PINECONE_INDEX_NAME,
            embedding=embeddings,
            namespace=PINECONE_NAMESPACE,
            text_key="text",
        )

