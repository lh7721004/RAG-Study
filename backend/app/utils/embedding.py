from typing import List
from functools import lru_cache
from sentence_transformers import SentenceTransformer
from app.core.config import settings


@lru_cache
def get_embedding_model() -> SentenceTransformer:
    return SentenceTransformer(settings.EMBEDDING_MODEL_NAME)


def embed_texts(texts: List[str]) -> List[List[float]]:
    model = get_embedding_model()
    vectors = model.encode(
        texts,
        normalize_embeddings=True
    )
    return vectors.tolist()


def embed_query(text: str) -> List[float]:
    model = get_embedding_model()
    vector = model.encode(
        text,
        normalize_embeddings=True
    )
    return vector.tolist()