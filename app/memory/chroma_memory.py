import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.Client()
collection = client.get_or_create_collection("semantic_memory")

model = SentenceTransformer("all-MiniLM-L6-v2")


def store_semantic_memory(text: str, metadata: dict):
    embedding = model.encode(text).tolist()

    collection.add(
        documents=[text],
        embeddings=[embedding],
        metadatas=[metadata],
        ids=[f"id_{abs(hash(text))}"]
    )


def retrieve_semantic_memory(query: str, k: int = 3):
    embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[embedding],
        n_results=k
    )

    if not results["documents"]:
        return []

    return results["documents"][0]
