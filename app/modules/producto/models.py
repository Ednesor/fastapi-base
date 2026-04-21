from sqlmodel import SQLModel, Field, Relationship, Column
from typing import Optional, List
from app.modules.categoria.models import CategoriaProductoLink
from sqlalchemy import JSON

class Producto(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    nombre: str
    descripcion: str
    precio_base: str
    imagen_url: List[str] = Field(default_factory=list, sa_column=Column(JSON))
    disponible: bool
    
    categorias: List["Categoria"] = Relationship(back_populates="productos", link_model=CategoriaProductoLink)