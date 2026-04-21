from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.core.database import get_session
from app.modules.categoria import service
from app.modules.categoria.schemas import CategoriaCreate, CategoriaUpdate, CategoriaResponse

router = APIRouter(prefix="/categorias", tags=["Categorías"])

@router.post("/", response_model=CategoriaResponse, status_code=201)
def create_categoria(
    categoria: CategoriaCreate,
    session: Session = Depends(get_session)
):
    """Crear una nueva categoría"""
    return service.create_categoria(session, categoria)

@router.get("/", response_model=list[CategoriaResponse])
def list_categorias(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    """Obtener todas las categorías"""
    return service.get_categorias(session, skip=skip, limit=limit)

@router.get("/{categoria_id}", response_model=CategoriaResponse)
def read_categoria(
    categoria_id: int,
    session: Session = Depends(get_session)
):
    """Obtener una categoría por ID"""
    categoria = service.get_categoria(session, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria

@router.put("/{categoria_id}", response_model=CategoriaResponse)
def update_categoria(
    categoria_id: int,
    categoria: CategoriaUpdate,
    session: Session = Depends(get_session)
):
    """Actualizar una categoría"""
    updated = service.update_categoria(session, categoria_id, categoria)
    if not updated:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return updated

@router.delete("/{categoria_id}", status_code=204)
def delete_categoria(
    categoria_id: int,
    session: Session = Depends(get_session)
):
    """Eliminar una categoría"""
    success = service.delete_categoria(session, categoria_id)
    if not success:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return None