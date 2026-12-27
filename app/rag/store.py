from langchain_huggingface import HuggingFaceEmbeddings

COLLECTION = "regulations"

# multilingual model, understands Arabic
embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-m3")