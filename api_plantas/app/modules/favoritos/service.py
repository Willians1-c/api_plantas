from sqlalchemy.orm import Session, joinedload
from app.modules.favoritos.models import Favorito
from app.modules.plantas.models import Enciclopedia
from app.core.exceptions import AppException


def list_user_favoritos(db: Session, usuario_id: int) -> list[dict]:
    favoritos = (
        db.query(Favorito)
        .options(joinedload(Favorito.planta))
        .filter(Favorito.usuario_id == usuario_id)
        .all()
    )
    return [
        {
            "planta_id": f.planta.id,
            "nombre_comun": f.planta.nombre_comun,
            "nombre_cientifico": f.planta.nombre_cientifico,
            "imagen": f.planta.imagen,
        }
        for f in favoritos
    ]


def add_favorito(db: Session, usuario_id: int, planta_id: int) -> dict:
    planta = db.query(Enciclopedia).filter(Enciclopedia.id == planta_id).first()
    if not planta:
        raise AppException(404, "La planta especificada no existe")

    existente = (
        db.query(Favorito)
        .filter(Favorito.usuario_id == usuario_id, Favorito.planta_id == planta_id)
        .first()
    )
    if existente:
        raise AppException(409, "Esta planta ya se encuentra en tus favoritos")

    nuevo = Favorito(usuario_id=usuario_id, planta_id=planta_id)
    db.add(nuevo)
    db.commit()

    return {"usuario_id": usuario_id, "planta_id": planta_id}


def remove_favorito(db: Session, usuario_id: int, planta_id: int) -> None:
    favorito = (
        db.query(Favorito)
        .filter(Favorito.usuario_id == usuario_id, Favorito.planta_id == planta_id)
        .first()
    )
    if not favorito:
        raise AppException(404, "La planta no se encuentra en tu lista de favoritos")

    db.delete(favorito)
    db.commit()
