from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from app.modules.producto.models import Producto
from app.modules.producto.schemas import ProductoCreate, ProductoUpdate

def create_producto(session: Session, producto_data: ProductoCreate) -> Producto:
    """Crear un nuevo producto"""
    producto = Producto(**producto_data.model_dump())
    session.add(producto)
    session.commit()
    session.refresh(producto)
    return producto

def get_producto(session: Session, producto_id: int) -> Producto | None:
    """Obtener un producto por ID con categorías"""
    statement = (
        select(Producto)
        .where(Producto.id == producto_id)
        .options(selectinload(Producto.categorias))
    )
    return session.exec(statement).first()

def get_productos(session: Session, skip: int = 0, limit: int = 100) -> list[Producto]:
    """Obtener todos los productos"""
    statement = (
        select(Producto)
        .offset(skip)
        .limit(limit)
        .options(selectinload(Producto.categorias))
    )
    return session.exec(statement).all()

def get_productos_por_categoria(session: Session, categoria_id: int) -> list[Producto]:
    """Obtener productos de una categoría específica"""
    from app.modules.categoria.models import Categoria
    statement = (
        select(Producto)
        .join(Producto.categorias)
        .where(Categoria.id == categoria_id)
        .options(selectinload(Producto.categorias))
    )
    return session.exec(statement).all()

def update_producto(session: Session, producto_id: int, producto_data: ProductoUpdate) -> Producto | None:
    """Actualizar un producto"""
    producto = session.get(Producto, producto_id)
    if not producto:
        return None
    
    update_data = producto_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(producto, key, value)
    
    session.add(producto)
    session.commit()
    session.refresh(producto)
    return producto

def delete_producto(session: Session, producto_id: int) -> bool:
    """Eliminar un producto"""
    producto = session.get(Producto, producto_id)
    if not producto:
        return False
    
    session.delete(producto)
    session.commit()
    return True

def add_categoria_to_producto(session: Session, producto_id: int, categoria_id: int) -> bool:
    """Asociar una categoría a un producto"""
    from app.modules.categoria.models import Categoria
    
    producto = session.get(Producto, producto_id)
    categoria = session.get(Categoria, categoria_id)
    
    if not producto or not categoria:
        return False
    
    if categoria not in producto.categorias:
        producto.categorias.append(categoria)
        session.add(producto)
        session.commit()
    
    return True

def remove_categoria_from_producto(session: Session, producto_id: int, categoria_id: int) -> bool:
    """Remover una categoría de un producto"""
    from app.modules.categoria.models import Categoria
    
    producto = session.get(Producto, producto_id)
    categoria = session.get(Categoria, categoria_id)
    
    if not producto or not categoria:
        return False
    
    if categoria in producto.categorias:
        producto.categorias.remove(categoria)
        session.add(producto)
        session.commit()
    
    return True