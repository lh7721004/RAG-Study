# RAG-Study

자연어 질의로 스터디/모임을 검색하는 RAG(Retrieval-Augmented Generation) 기반 백엔드 서비스

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, Pydantic
- **Vector DB**: ChromaDB (코사인 유사도, HNSW 인덱스)
- **RDBMS**: MySQL
- **Embedding**: SentenceTransformers (`jhgan/ko-sroberta-multitask`)
- **Package Manager**: uv

## Getting Started

```bash
cd backend
uv sync
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Seed Data

```bash
cd backend
uv run python -m app.scripts.seed_studies
```

1,500개의 스터디 더미 데이터를 MySQL + ChromaDB에 삽입합니다.

## Contributors

| | Name | GitHub |
|---|---|---|
| <img src="https://github.com/lh7721004.png" width="60"> | **김이현** | [@lh7721004](https://github.com/lh7721004) |
| <img src="https://github.com/LxNx-Hn.png" width="60"> | **KiKi** | [@LxNx-Hn](https://github.com/LxNx-Hn) |
