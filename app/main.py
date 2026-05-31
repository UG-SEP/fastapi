from fastapi import FastAPI,APIRouter
from sqlalchemy import text
from app.api.routers import router as api_router
from app.db.base import Base
from app.db.session import engine
app = FastAPI()

app.include_router(api_router)
print(Base.metadata.tables.keys())
Base.metadata.create_all(
    bind=engine
)


@app.on_event("startup")
def startup():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))

    print("✅ Database Connected Successfully")