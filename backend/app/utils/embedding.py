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
    result = vector.tolist()
    print(f"\n[Step 2] 쿼리 임베딩 변환")
    print(f"  입력 텍스트: \"{text}\"")
    print(f"  벡터 차원: {len(result)}차원")
    print(f"  벡터 앞 5개 값: {[round(v, 4) for v in result[:5]]}")
    return result