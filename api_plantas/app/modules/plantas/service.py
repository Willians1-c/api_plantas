from sqlalchemy import or_
from sqlalchemy.orm import Session, selectinload
from app.modules.plantas.models import Enciclopedia
from app.modules.categorias.models import Categoria
from app.modules.bitacoras.models import Bitacora
from app.modules.plantas.schemas import PlantaCreateRequest, PlantaPatchRequest
from app.core.exceptions import AppException
from app.core.utils import ensure_non_empty_patch


def _resolve_categorias(db: Session, categorias_ids: list[int]) -> list[Categoria]:
    if not categorias_ids:
        return []
    unique_ids = list(set(categorias_ids))
    categorias = db.query(Categoria).filter(Categoria.id.in_(unique_ids)).all()
    if len(categorias) != len(unique_ids):
        raise AppException(400, "Una o más categorías especificadas no existen")
    return categorias


def list_plantas(
    db: Session,
    page: int,
    limit: int,
    categoria_id: int | None = None,
    buscar: str | None = None,
) -> dict:
    query = db.query(Enciclopedia).options(selectinload(Enciclopedia.categorias))

    if categoria_id is not None:
        query = query.join(Enciclopedia.categorias).filter(Categoria.id == categoria_id)

    if buscar:
        patron = f"%{buscar.strip()}%"
        query = query.filter(
            or_(
                Enciclopedia.nombre_comun.ilike(patron),
                Enciclopedia.nombre_cientifico.ilike(patron),
            )
        )

    total = query.distinct().count()
    plantas = (
        query.order_by(Enciclopedia.nombre_comun.asc())
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    data = [
        {
            "id": p.id,
            "nombre_comun": p.nombre_comun,
            "nombre_cientifico": p.nombre_cientifico,
            "imagen": p.imagen,
            "categorias": [{"id": c.id, "nombre": c.nombre} for c in p.categorias],
        }
        for p in plantas
    ]

    return {
        "pagination": {"page": page, "limit": limit, "total": total},
        "data": data,
    }


def get_planta_detail(db: Session, planta_id: int) -> dict:
    planta = (
        db.query(Enciclopedia)
        .options(selectinload(Enciclopedia.categorias))
        .filter(Enciclopedia.id == planta_id)
        .first()
    )
    if not planta:
        raise AppException(404, "Planta no encontrada")

    return {
        "id": planta.id,
        "nombre_comun": planta.nombre_comun,
        "nombre_cientifico": planta.nombre_cientifico,
        "imagen": planta.imagen,
        "habitat": planta.habitat,
        "descripcion": planta.descripcion,
        "recomendaciones": planta.recomendaciones,
        "categorias": [{"id": c.id, "nombre": c.nombre} for c in planta.categorias],
    }


def create_planta(db: Session, payload: PlantaCreateRequest) -> dict:
    cientifico = payload.nombre_cientifico.strip()
    if db.query(Enciclopedia).filter(Enciclopedia.nombre_cientifico == cientifico).first():
        raise AppException(409, "Ya existe una planta registrada con ese nombre científico")

    categorias = _resolve_categorias(db, payload.categorias_ids)

    nueva_planta = Enciclopedia(
        nombre_comun=payload.nombre_comun.strip(),
        nombre_cientifico=cientifico,
        imagen=payload.imagen,
        habitat=payload.habitat,
        descripcion=payload.descripcion,
        recomendaciones=payload.recomendaciones,
        categorias=categorias,
    )
    db.add(nueva_planta)
    db.commit()
    db.refresh(nueva_planta)

    return {
        "id": nueva_planta.id,
        "nombre_comun": nueva_planta.nombre_comun,
        "nombre_cientifico": nueva_planta.nombre_cientifico,
    }


def update_planta(db: Session, planta_id: int, payload: PlantaPatchRequest) -> dict:
    planta = (
        db.query(Enciclopedia)
        .options(selectinload(Enciclopedia.categorias))
        .filter(Enciclopedia.id == planta_id)
        .first()
    )
    if not planta:
        raise AppException(404, "Planta no encontrada")

    update_data = payload.model_dump(exclude_unset=True)
    ensure_non_empty_patch(update_data)

    if "nombre_cientifico" in update_data and update_data["nombre_cientifico"] is not None:
        nuevo_cientifico = update_data["nombre_cientifico"].strip()
        duplicada = (
            db.query(Enciclopedia)
            .filter(Enciclopedia.nombre_cientifico == nuevo_cientifico, Enciclopedia.id != planta_id)
            .first()
        )
        if duplicada:
            raise AppException(409, "Ya existe otra planta con ese nombre científico")
        planta.nombre_cientifico = nuevo_cientifico

    if "nombre_comun" in update_data and update_data["nombre_comun"] is not None:
        planta.nombre_comun = update_data["nombre_comun"].strip()

    if "imagen" in update_data:
        planta.imagen = update_data["imagen"]

    if "habitat" in update_data:
        planta.habitat = update_data["habitat"]

    if "descripcion" in update_data and update_data["descripcion"] is not None:
        planta.descripcion = update_data["descripcion"]

    if "recomendaciones" in update_data:
        planta.recomendaciones = update_data["recomendaciones"]

    if "categorias_ids" in update_data and update_data["categorias_ids"] is not None:
        planta.categorias = _resolve_categorias(db, update_data["categorias_ids"])

    db.commit()
    db.refresh(planta)

    return {
        "id": planta.id,
        "nombre_comun": planta.nombre_comun,
        "nombre_cientifico": planta.nombre_cientifico,
    }


def delete_planta(db: Session, planta_id: int) -> None:
    planta = db.query(Enciclopedia).filter(Enciclopedia.id == planta_id).first()
    if not planta:
        raise AppException(404, "Planta no encontrada")
    if db.query(Bitacora.id).filter(Bitacora.planta_id == planta_id).first():
        raise AppException(409, "No se puede eliminar la planta porque tiene anotaciones en bitácoras")

    db.delete(planta)
    db.commit()
