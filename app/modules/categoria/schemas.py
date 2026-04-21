from sqlmodel import SQLModel
from typing import Optional

class CategoriaCreate(SQLModel):
    """Schema para crear una categoría"""
    name: str
    description: str

class CategoriaUpdate(SQLModel):
    """Schema para actualizar una categoría"""
    name: Optional[str] = None
    description: Optional[str] = None

class CategoriaResponse(SQLModel):
    """Schema de respuesta para categoría"""
    id: int
    name: str
    description: str