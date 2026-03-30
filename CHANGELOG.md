# Changelog

## 커밋 1: `7e2f984` — feature: backend 구현

> 백엔드 전체 프로젝트 초기 구현 (24개 파일, +3,702줄)

### 새로 추가된 파일 목록

| 파일 경로 | 설명 |
|---|---|
| `.gitignore` | Git 무시 패턴 설정 |
| `README.md` | 프로젝트 README |
| `backend/.python-version` | Python 버전 고정 |
| `backend/pyproject.toml` | 프로젝트 메타데이터 및 의존성 |
| `backend/requirements.txt` | pip 호환 의존성 목록 |
| `backend/uv.lock` | uv 락파일 |
| `backend/main.py` | 앱 진입점 (uvicorn 실행) |
| `backend/app/main.py` | FastAPI 앱 생성 및 라우터 등록 |
| `backend/app/core/config.py` | 환경설정 (DB URL, ChromaDB 경로, 임베딩 모델명 등) |
| `backend/app/db/mysql.py` | MySQL 세션/엔진 설정 |
| `backend/app/db/chroma.py` | ChromaDB 컬렉션 연결 |
| `backend/app/models/db_models.py` | SQLAlchemy ORM 모델 (`StudyGroup`) |
| `backend/app/models/schemas.py` | Pydantic 응답 스키마 (`SearchItem`, `SearchResponse` 등) |
| `backend/app/dto/study/command_dto.py` | 생성/수정/삭제 요청·응답 DTO |
| `backend/app/dto/study/query_dto.py` | 조회/검색 요청·응답 DTO |
| `backend/app/repositories/study/command.py` | 스터디 CRUD 레포지토리 (쓰기) |
| `backend/app/repositories/study/query.py` | 스터디 조회 레포지토리 (읽기) |
| `backend/app/services/study/command_service.py` | 스터디 생성·수정·삭제 비즈니스 로직 |
| `backend/app/services/study/query_service.py` | 스터디 조회·RAG 검색 비즈니스 로직 |
| `backend/app/routers/studies.py` | REST API 엔드포인트 (`/studies`) |
| `backend/app/routers/rag.py` | RAG 검색 엔드포인트 (`/rag`) |
| `backend/app/utils/embedding.py` | SentenceTransformer 임베딩 유틸 |
| `backend/app/scripts/seed_studies.py` | 시드 데이터 스크립트 |

### 아키텍처 요약

```
routers (API 계층)
  └─ services (비즈니스 로직)
       ├─ repositories (DB 접근)
       │    └─ MySQL (SQLAlchemy)
       └─ ChromaDB (벡터 검색)
            └─ utils/embedding.py (SentenceTransformer)
```

- **Command/Query 분리**: 서비스, 레포지토리, DTO 모두 `command`와 `query`로 나뉨
- **RAG 검색 흐름**: 사용자 질의 → 임베딩 → ChromaDB 유사도 검색 → MySQL에서 상세 정보 조회 → 응답 생성

---

## 커밋 2: `fe3436f` — fix: 검색 정확도 개선

> 8개 파일 변경, +56줄, -22줄

### 변경 요약

| 파일 | 변경 내용 |
|---|---|
| `backend/app/core/config.py` | 임베딩 모델 변경 + 카테고리 키워드 사전 추가 |
| `backend/app/services/study/query_service.py` | 쿼리에서 카테고리 자동 추출 로직 추가 + 검색 결과 후처리 개선 |
| `backend/app/dto/study/query_dto.py` | 타입 힌트 호환성 수정 |
| `backend/app/models/schemas.py` | 타입 힌트 호환성 수정 |
| `backend/app/repositories/study/command.py` | 타입 힌트 호환성 수정 |
| `backend/app/repositories/study/query.py` | 타입 힌트 호환성 수정 |
| `backend/app/services/study/command_service.py` | 타입 힌트 호환성 수정 |
| `backend/app/utils/embedding.py` | 타입 힌트 호환성 수정 |

### 상세 변경 내역

#### 1. 임베딩 모델 변경 (`config.py`)

```diff
- EMBEDDING_MODEL_NAME: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
+ EMBEDDING_MODEL_NAME: str = "jhgan/ko-sroberta-multitask"
```

- **이유**: 다국어 범용 모델에서 **한국어 특화 모델**로 교체하여 한국어 검색 정확도 향상

#### 2. 카테고리 키워드 사전 추가 (`config.py`)

```python
CATEGORY_KEYWORDS: dict = {
    "IT/개발": ["코딩", "프로그래밍", "개발", "백엔드", "프론트엔드", ...],
    "어학/자격증": ["토익", "토플", "영어", "일본어", ...],
    "운동/액티비티": ["운동", "조깅", "러닝", "헬스", ...],
    "취미/친목": ["보드게임", "맛집", "영화", ...],
    "문화/예술": ["사진", "출사", "드로잉", ...],
    "경제/비즈니스": ["주식", "코인", "투자", ...],
    "취업/커리어": ["자소서", "면접", "취업", ...],
    "생활/기타": ["미라클모닝", "반찬", "산책", ...],
    "대학생활": ["캡스톤", "팀플", "족보", ...],
}
```

- 9개 카테고리, 각각 관련 키워드 매핑

#### 3. 검색 로직 개선 (`query_service.py`)

**3-1. 쿼리에서 카테고리 자동 추출 함수 추가**

```python
def _extract_category_from_query(query: str) -> Optional[str]:
    for category, keywords in settings.CATEGORY_KEYWORDS.items():
        for keyword in sorted(keywords, key=len, reverse=True):
            if keyword.lower() in query.lower():
                return category
    return None
```

- 사용자가 카테고리를 명시하지 않아도, 검색어에서 키워드를 매칭하여 카테고리 자동 필터링
- 긴 키워드부터 매칭하여 더 구체적인 키워드 우선 적용

**3-2. 검색 결과 수 동적 조절**

```diff
+ n_results = payload.top_k * 4 if category_filter else payload.top_k

  result = collection.query(
      query_embeddings=[query_embedding],
-     n_results=payload.top_k
+     n_results=n_results
  )
```

- 카테고리 필터가 있으면 ChromaDB에서 **4배 더 많은 후보**를 가져온 후 필터링
- 벡터 검색 → 카테고리 필터 순으로 적용하여 정확도 향상

**3-3. 최종 결과 수 제한**

```diff
+ items = items[:payload.top_k]
```

- 필터링 후 `top_k` 개수만큼만 잘라서 반환

#### 4. 타입 힌트 호환성 수정 (6개 파일 공통)

```diff
- list[str]       →  List[str]
- dict[str, ...]  →  Dict[str, ...]
- str | None      →  Optional[str]
- Type | None     →  Optional[Type]
```

- Python 3.9 이하 호환을 위해 `typing` 모듈의 제네릭 타입 사용으로 통일
- `X | Y` 유니온 문법 → `Optional[X]`로 변경
