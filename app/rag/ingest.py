import re

from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore

from app.config import settings
from app.rag.store import COLLECTION, embeddings

# 1. read the file
with open("data/regulations/study_system.txt", encoding="utf-8") as f:
    text = f.read()

# 2. split it: one chunk per article
chunks = re.split(r"\n(?=مادة \()", text)

# 3. make a document from each chunk, first line is the title
docs = []
for chunk in chunks:
    chunk = chunk.strip()
    title = chunk.split("\n")[0]
    docs.append(Document(page_content=chunk, metadata={"title": title}))

# 4. embed and save in Qdrant (delete the old collection first)
QdrantVectorStore.from_documents(
    docs,
    embeddings,
    url=settings.qdrant_url,
    collection_name=COLLECTION,
    force_recreate=True,
)

print(f"{len(docs)} chunks saved")