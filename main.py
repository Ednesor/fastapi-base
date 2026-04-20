from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlmodel import SQLModel
from app.core.database import engine
from app.modules.example.models import Example  # Importar los modelos


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code here
    SQLModel.metadata.create_all(bind=engine)
    yield
    # Shutdown code here


app = FastAPI(title="FastAPI Base", lifespan=lifespan)


