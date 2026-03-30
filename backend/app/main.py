from fastapi import FastAPI
from app.core.config import settings
from app.db.mysql import Base, engine
from app.db.chroma import get_collection
from app.routers.studies import router as studies_router
from app.routers.rag import router as rag_router

app = FastAPI(title=settings.APP_NAME)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    get_collection()


@app.get("/health")
def health():
    return {"status": "ok", "service": settings.APP_NAME}


app.include_router(studies_router, prefix=settings.API_PREFIX)
app.include_router(rag_router, prefix=settings.API_PREFIX)