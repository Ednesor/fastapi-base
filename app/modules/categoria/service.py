from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from app.modules.categoria.models import Categoria
from app.modules.categoria.schemas import CategoriaCreate, CategoriaUpdate

def create_categoria(session: Session, categoria_data: CategoriaCreate) -> Categoria:
    """Crear una nueva categoría"""
    categoria = Categoria(**categoria_data.model_dump())
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return categoria

def get_categoria(session: Session, categoria_id: int) -> Categoria | None:
    """Obtener una categoría por ID"""
    statement = (
        select(Categoria)
        .where(Categoria.id == categoria_id)
        .options(selectinload(Categoria.productos))
    )
    return session.exec(statement).first()

def get_categorias(session: Session, skip: int = 0, limit: int = 100) -> list[Categoria]:
    """Obtener todas las categorías"""
    statement = (
        select(Categoria)
        .offset(skip)
        .limit(limit)
        .options(selectinload(Categoria.productos))
    )
    return session.exec(statement).all()

def update_categoria(session: Session, categoria_id: int, categoria_data: CategoriaUpdate) -> Categoria | None:
    """Actualizar una categoría"""
    categoria = session.get(Categoria, categoria_id)
    if not categoria:
        return None
    
    update_data = categoria_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(categoria, key, value)
    
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return categoria

def delete_categoria(session: Session, categoria_id: int) -> bool:
    """Eliminar una categoría"""
    categoria = session.get(Categoria, categoria_id)
    if not categoria:
        return False
    
    session.delete(categoria)
    session.commit()
    return True