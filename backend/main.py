from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from sqlmodel import SQLModel

from db import engine, get_session


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)

# Dependency marker for DB session
session_dep = Depends(get_session)


@app.get("/")
def read_root():
    return {"message": "Hello, World"}
