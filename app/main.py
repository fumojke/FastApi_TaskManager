from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from app.models.base import Base
from app.db.session import engine

from app.db.session import engine, Base
from app.routers import router as tasks_router
from app.routers import router as categories_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield
    print("Выключение приложения")


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=,
    allow_methods=["*"],
)

app.include_router(tasks_router)
app.include_router(categories_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8080)
