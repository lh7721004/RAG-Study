from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Study RAG API"
    API_PREFIX: str = "/api"

    MYSQL_URL: str = "mysql+pymysql://root:1234@127.0.0.1:3306/study_rag?charset=utf8mb4"

    CHROMA_PATH: str = "./chroma_db"
    CHROMA_COLLECTION: str = "study_groups"

    EMBEDDING_MODEL_NAME: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()