from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.database import create_tables_and_db, get_session
from app.routers.tasks import router as task_router
from app.middlewares.time_middleware import log_time
from fastapi.middleware.cors import CORSMiddleware



@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables_and_db()
    yield
    print("Cerrando session")


app = FastAPI(lifespan=lifespan)

app.include_router(router=task_router, prefix="/tasks", tags=["Tasks"])

app.middleware("http")(log_time)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", tags=["Health"])
async def health():
    return {"API": "OK"}

