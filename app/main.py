from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import notes, tags
from app.database import create_db_and_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(
    title="Note_API",
    description="REST API para gestionar Notas",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.include_router(notes.router)
app.include_router(tags.router)


@app.get("/")
async def index():
    pass
