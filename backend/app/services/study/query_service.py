from typing import Optional, List
from sqlalchemy.orm import Session
from app.core.config import settings
from app.db.chroma import get_collection
from app.dto.study.query_dto import (
    StudyDetailResponse,
    StudyListItemResponse,
    StudySearchItemResponse,
    StudySearchRequest,
    StudySearchResponse,
)
from app.repositories.study.query import (
    get_study_by_id as get_study_by_id_repo,
    get_studies_by_ids as get_studies_by_ids_repo,
    list_studies as list_studies_repo,
)
from app.utils.embedding import embed_query
from app.utils.llm import generate_answer


def _extract_category_from_query(query: str) -> Optional[str]:
    for category, keywords in settings.CATEGORY_KEYWORDS.items():
        for keyword in sorted(keywords, key=len, reverse=True):
            if keyword.lower() in query.lower():
                return category
    return None


def _extract_days_from_query(query: str) -> Optional[List[str]]:
    for keyword, days in sorted(settings.DAY_KEYWORDS.items(), key=lambda x: len(x[0]), reverse=True):
        if keyword in query:
            return days
    return None


def get_study_by_id(db: Session, study_id: int) -> Optional[StudyDetailResponse]:
    study = get_study_by_id_repo(db, study_id)
    if not study:
        return None
    return StudyDetailResponse.model_validate(study)


def list_studies(db: Session) -> List[StudyListItemResponse]:
    studies = list_studies_repo(db)
    return [StudyListItemResponse.model_validate(study) for study in studies]


def _build_context(items: List[StudySearchItemResponse]) -> str:
    if not items:
        return "검색 결과 없음"
    lines = []
    for i, item in enumerate(items, 1):
        lines.append(
            f"{i}. {item.title}\n"
            f"   카테고리: {item.category} | 장소: {item.location} | 시간: {item.meeting_time}\n"
            f"   설명: {item.description}\n"
            f"   관련도: {item.score * 100:.1f}%"
        )
    return "\n\n".join(lines)


def _build_answer(query: str, items: List[StudySearchItemResponse]) -> str:
    if not items:
        return f"'{query}'와 관련된 모집 결과를 찾지 못했습니다."

    context = _build_context(items)

    print(f"\n[Step 7] LLM 응답 생성")
    print(f"  컨텍스트 길이: {len(context)}자 ({len(items)}개 항목)")

    answer = generate_answer(query, context)

    print(f"  LLM 응답: {answer}")

    return answer


def search_studies(db: Session, payload: StudySearchRequest) -> StudySearchResponse:
    collection = get_collection()

    # --- Step 1: 쿼리 분석 ---
    category_filter = payload.category
    if not category_filter:
        category_filter = _extract_category_from_query(payload.query)

    day_filter = _extract_days_from_query(payload.query)

    print(f"\n[Step 1] 쿼리 분석 (키워드 추출)")
    print(f"  카테고리 추출: \"{payload.query}\" → {category_filter}")
    print(f"  요일 추출:    \"{payload.query}\" → {day_filter}")

    # --- Step 2: 임베딩 (embed_query 내부에서 print) ---
    query_embedding = embed_query(payload.query)

    # --- Step 3: ChromaDB 벡터 검색 ---
    has_filter = category_filter or day_filter
    n_results = payload.top_k * 4 if has_filter else payload.top_k

    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    raw_ids = result["ids"][0] if result["ids"] else []
    raw_distances = result["distances"][0] if result.get("distances") else []
    ordered_ids = [int(x) for x in raw_ids]

    print(f"\n[Step 3] ChromaDB 벡터 유사도 검색")
    print(f"  요청 개수: {n_results}개 (top_k={payload.top_k} × {'4 (필터 있음)' if has_filter else '1'})")
    print(f"  반환된 ID: {ordered_ids}")
    print(f"  유사도 거리: {[round(d, 4) for d in raw_distances]}")

    # --- Step 4: MySQL 필터링 ---
    print(f"\n[Step 4] MySQL 필터링")
    print(f"  입력 ID: {len(ordered_ids)}개")
    print(f"  필터 조건: category={category_filter}, meeting_days={day_filter}, location={payload.location}, only_open={payload.only_open}")

    studies = get_studies_by_ids_repo(
        db=db,
        ids=ordered_ids,
        category=category_filter,
        location=payload.location,
        only_open=payload.only_open,
        meeting_days=day_filter,
    )

    print(f"  필터 후 결과: {len(studies)}개")
    for s in studies:
        print(f"    - [id={s.id}] {s.title} | {s.category} | {s.meeting_time}")

    # --- Step 5: 스코어 계산 + 정렬 ---
    study_map = {study.id: study for study in studies}
    items: List[StudySearchItemResponse] = []

    print(f"\n[Step 5] 스코어 계산 및 필터링 (score = 1 - distance, 기준: > 0.2)")

    for index, study_id in enumerate(ordered_ids):
        study = study_map.get(study_id)
        if not study:
            continue

        distance = raw_distances[index] if index < len(raw_distances) else 1.0
        score = round(max(0.0, 1.0 - float(distance)), 4)

        if score <= 0.2:
            print(f"    ✗ [id={study_id}] score={score} (제거됨: 0.2 이하)")
            continue

        print(f"    ✓ [id={study_id}] distance={round(distance, 4)} → score={score} | {study.title}")

        items.append(
            StudySearchItemResponse(
                id=study.id,
                title=study.title,
                category=study.category,
                location=study.location,
                meeting_time=study.meeting_time,
                description=study.description,
                score=score
            )
        )

    # --- Step 6: top_k 자르기 + 응답 생성 ---
    items = items[:payload.top_k]

    print(f"\n[Step 6] 최종 결과 (상위 {payload.top_k}개)")
    for i, item in enumerate(items):
        print(f"  {i+1}. [id={item.id}] {item.title} | score={item.score}")

    return StudySearchResponse(
        answer=_build_answer(payload.query, items),
        items=items
    )