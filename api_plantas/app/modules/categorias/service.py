from sqlalchemy.orm import Session
from app.modules.categorias.models import Categoria
from app.modules.categorias.schemas import CategoriaCreateRequest, CategoriaPatchRequest
from app.core.exceptions import AppException
from app.core.utils import ensure_non_empty_patch


def list_categorias(db: Session) -> list[dict]:
    categorias = db.query(Categoria).order_by(Categoria.nombre.asc()).all()
    return [
        {
            "id": c.id,
            "nombre": c.nombre,
            "descripcion": c.descripcion,
        }
        for c in categorias
    ]


def create_categoria(db: Session, payload: CategoriaCreateRequest) -> dict:
    nombre_limpio = payload.nombre.strip()
    if db.query(Categoria).filter(Categoria.nombre == nombre_limpio).first():
        raise AppException(409, "Ya existe una categoría con ese nombre")

    nueva = Categoria(
        nombre=nombre_limpio,
        descripcion=payload.descripcion,
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)

    return {
        "id": nueva.id,
        "nombre": nueva.nombre,
        "descripcion": nueva.descripcion,
    }


def update_categoria(db: Session, categoria_id: int, payload: CategoriaPatchRequest) -> dict:
    categoria = db.query(Categoria).filter(Categoria.id == categoria_id).first()
    if not categoria:
        raise AppException(404, "Categoría no encontrada")

    update_data = payload.model_dump(exclude_unset=True)
    ensure_non_empty_patch(update_data)

    if "nombre" in update_data and update_data["nombre"] is not None:
        nuevo_nombre = update_data["nombre"].strip()
        duplicada = (
            db.query(Categoria)
            .filter(Categoria.nombre == nuevo_nombre, Categoria.id != categoria_id)
            .first()
        )
        if duplicada:
            raise AppException(409, "Ya existe otra categoría con ese nombre")
        categoria.nombre = nuevo_nombre

    if "descripcion" in update_data:
        categoria.descripcion = update_data["descripcion"]

    db.commit()
    db.refresh(categoria)

    return {
        "id": categoria.id,
        "nombre": categoria.nombre,
        "descripcion": categoria.descripcion,
    }


def delete_categoria(db: Session, categoria_id: int) -> None:
    categoria = db.query(Categoria).filter(Categoria.id == categoria_id).first()
    if not categoria:
        raise AppException(404, "Categoría no encontrada")

    db.delete(categoria)
    db.commit()
