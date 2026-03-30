import chromadb
from app.core.config import settings

client = chromadb.PersistentClient(path=settings.CHROMA_PATH)


def get_collection():
    try:
        return client.get_collection(settings.CHROMA_COLLECTION)
    except Exception:
        return client.create_collection(
            name=settings.CHROMA_COLLECTION,
            metadata={"hnsw:space": "cosine"}
        )