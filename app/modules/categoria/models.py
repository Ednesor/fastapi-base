from sqlmodel import SQLModel, Field, Column, Integer, ForeignKey, Relationship
from typing import Optional, List

class CategoriaProductoLink(SQLModel, table=True):
  __tablename__ = "categoria_producto_link"
  categoria_id: int = Field(
    sa_column=Column(Integer, ForeignKey("categoria.id", ondelete="CASCADE"), primary_key=True, nullable=False)
  )
  producto_id: int = Field(
    sa_column=Column(Integer, ForeignKey("producto.id", ondelete="CASCADE"), primary_key=True, nullable=False)
  )

class Categoria(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str
    description: str
    
    productos: List["Producto"] = Relationship(back_populates="categorias", link_model=CategoriaProductoLink)
