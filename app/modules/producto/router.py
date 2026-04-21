from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.core.database import get_session
from app.modules.producto import service
from app.modules.producto.schemas import (
    ProductoCreate, 
    ProductoUpdate, 
    ProductoResponse, 
    ProductoDetailResponse
)

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.post("/", response_model=ProductoResponse, status_code=201)
def create_producto(
    producto: ProductoCreate,
    session: Session = Depends(get_session)
):
    """Crear un nuevo producto"""
    return service.create_producto(session, producto)

@router.get("/", response_model=list[ProductoResponse])
def list_productos(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    """Obtener todos los productos"""
    return service.get_productos(session, skip=skip, limit=limit)

@router.get("/{producto_id}", response_model=ProductoDetailResponse)
def read_producto(
    producto_id: int,
    session: Session = Depends(get_session)
):
    """Obtener un producto por ID con sus categorías"""
    producto = service.get_producto(session, producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@router.put("/{producto_id}", response_model=ProductoResponse)
def update_producto(
    producto_id: int,
    producto: ProductoUpdate,
    session: Session = Depends(get_session)
):
    """Actualizar un producto"""
    updated = service.update_producto(session, producto_id, producto)
    if not updated:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return updated

@router.delete("/{producto_id}", status_code=204)
def delete_producto(
    producto_id: int,
    session: Session = Depends(get_session)
):
    """Eliminar un producto"""
    success = service.delete_producto(session, producto_id)
    if not success:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return None

@router.get("/categoria/{categoria_id}", response_model=list[ProductoResponse])
def list_productos_por_categoria(
    categoria_id: int,
    session: Session = Depends(get_session)
):
    """Obtener todos los productos de una categoría"""
    return service.get_productos_por_categoria(session, categoria_id)

@router.post("/{producto_id}/categorias/{categoria_id}", status_code=201)
def add_categoria_to_producto(
    producto_id: int,
    categoria_id: int,
    session: Session = Depends(get_session)
):
    """Asociar una categoría a un producto"""
    success = service.add_categoria_to_producto(session, producto_id, categoria_id)
    if not success:
        raise HTTPException(status_code=404, detail="Producto o categoría no encontrados")
    return {"message": "Categoría asociada al producto"}

@router.delete("/{producto_id}/categorias/{categoria_id}", status_code=204)
def remove_categoria_from_producto(
    producto_id: int,
    categoria_id: int,
    session: Session = Depends(get_session)
):
    """Remover una categoría de un producto"""
    success = service.remove_categoria_from_producto(session, producto_id, categoria_id)
    if not success:
        raise HTTPException(status_code=404, detail="Producto o categoría no encontrados")
    return None