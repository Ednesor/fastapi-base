from sqlmodel import SQLModel
from typing import Optional

class ProductoCreate(SQLModel):
    """Schema para crear un producto"""
    nombre: str
    descripcion: str
    precio_base: str
    imagen_url: list[str] = []
    disponible: bool = True

class ProductoUpdate(SQLModel):
    """Schema para actualizar un producto"""
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio_base: Optional[str] = None
    imagen_url: Optional[list[str]] = None
    disponible: Optional[bool] = None

class ProductoResponse(SQLModel):
    """Schema de respuesta para producto"""
    id: int
    nombre: str
    descripcion: str
    precio_base: str
    imagen_url: list[str]
    disponible: bool

class ProductoDetailResponse(ProductoResponse):
    """Schema con detalles y categorías asociadas"""
    categorias: list["CategoriaSimple"] = []

class CategoriaSimple(SQLModel):
    """Schema simplificado de categoría para incluir en producto"""
    id: int
    name: str