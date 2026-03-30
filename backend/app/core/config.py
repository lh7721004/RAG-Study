from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Study RAG API"
    API_PREFIX: str = "/api"

    MYSQL_URL: str = "mysql+pymysql://root:1234@127.0.0.1:3306/study_rag?charset=utf8mb4"

    CHROMA_PATH: str = "./chroma_db"
    CHROMA_COLLECTION: str = "study_groups"

    EMBEDDING_MODEL_NAME: str = "jhgan/ko-sroberta-multitask"

    CATEGORY_KEYWORDS: dict = {
        "IT/개발": ["코딩", "프로그래밍", "개발", "백엔드", "프론트엔드", "리액트", "파이썬", "자바", "코테", "알고리즘", "딥러닝", "머신러닝", "AI", "해커톤"],
        "어학/자격증": ["토익", "토플", "영어", "일본어", "중국어", "자격증", "컴활", "정처기", "JLPT", "HSK"],
        "운동/액티비티": ["운동", "조깅", "러닝", "헬스", "풋살", "축구", "배드민턴", "등산", "산행", "라이딩", "자전거"],
        "취미/친목": ["보드게임", "맛집", "영화", "술", "와인", "위스키", "번개", "친목", "모임"],
        "문화/예술": ["사진", "출사", "드로잉", "그림", "전시", "기타", "음악", "공예", "필카"],
        "경제/비즈니스": ["주식", "코인", "비트코인", "투자", "부동산", "경매", "창업", "재테크", "금융", "경제"],
        "취업/커리어": ["자소서", "면접", "취업", "이력서", "포트폴리오", "멘토링", "NCS", "직무"],
        "생활/기타": ["미라클모닝", "반찬", "산책", "청소", "중고거래", "자취"],
        "대학생활": ["캡스톤", "팀플", "족보", "시험", "학식", "공강", "도서관"],
    }

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()