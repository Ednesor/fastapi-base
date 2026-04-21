from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from sqlmodel import SQLModel
from app.core.database import engine
from app.modules.categoria.models import Categoria, CategoriaProductoLink 
from app.modules.categoria.router import router as categoria_router
from app.modules.producto.models import Producto
from app.modules.producto.router import router as producto_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code here
    SQLModel.metadata.create_all(bind=engine)
    yield
    # Shutdown code here


app = FastAPI(title="FoodStore API", lifespan=lifespan)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(categoria_router)
app.include_router(producto_router)
app.include_router(categoria_router)

