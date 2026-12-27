from langchain_qdrant import QdrantVectorStore

from app.config import settings
from app.rag.store import COLLECTION, embeddings

# connect to the collection we already saved
vector_store = QdrantVectorStore.from_existing_collection(
    embedding=embeddings,
    url=settings.qdrant_url,
    collection_name=COLLECTION,
)

def search(question: str) -> list[dict]:
    """Find the 3 articles closest to the question."""
    docs = vector_store.similarity_search(question,k=5)
    return [{"title": doc.metadata["title"], "text": doc.page_content} for doc in docs]

