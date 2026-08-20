from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from routers.tasks import router as tasks_router
from routers.categories import router as categories_router

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)

app.include_router(tasks_router)
app.include_router(categories_router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8080)
