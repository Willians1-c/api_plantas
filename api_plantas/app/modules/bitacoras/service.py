from sqlalchemy.orm import Session
from app.modules.bitacoras.models import Bitacora
from app.modules.plantas.models import Enciclopedia
from app.modules.bitacoras.schemas import BitacoraCreateRequest, BitacoraPatchRequest
from app.core.exceptions import AppException
from app.core.utils import ensure_non_empty_patch


def list_bitacoras(db: Session, usuario_id: int, planta_id: int | None = None) -> list[dict]:
    query = (
        db.query(Bitacora)
        .filter(Bitacora.usuario_id == usuario_id)
    )
    if planta_id is not None:
        query = query.filter(Bitacora.planta_id == planta_id)

    registros = query.order_by(Bitacora.fecha_registro.desc(), Bitacora.id.desc()).all()

    return [
        {
            "id": b.id,
            "planta_id": b.planta_id,
            "anotacion": b.anotacion,
            "fecha_registro": b.fecha_registro.isoformat() + "Z",
        }
        for b in registros
    ]


def create_bitacora(db: Session, usuario_id: int, payload: BitacoraCreateRequest) -> dict:
    planta = db.query(Enciclopedia).filter(Enciclopedia.id == payload.planta_id).first()
    if not planta:
        raise AppException(404, "La planta indicada no existe en la enciclopedia")

    nueva = Bitacora(
        usuario_id=usuario_id,
        planta_id=planta.id,
        anotacion=payload.anotacion.strip(),
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)

    return {
        "id": nueva.id,
        "usuario_id": nueva.usuario_id,
        "planta_id": nueva.planta_id,
        "anotacion": nueva.anotacion,
        "fecha_registro": nueva.fecha_registro.isoformat() + "Z",
    }


def update_bitacora(
    db: Session,
    bitacora_id: int,
    usuario_id: int,
    payload: BitacoraPatchRequest,
) -> dict:
    bitacora = db.query(Bitacora).filter(Bitacora.id == bitacora_id).first()
    if not bitacora:
        raise AppException(404, "Anotación de bitácora no encontrada")
    if bitacora.usuario_id != usuario_id:
        raise AppException(403, "No tienes permiso para editar esta anotación")

    update_data = payload.model_dump(exclude_unset=True)
    ensure_non_empty_patch(update_data)

    if "planta_id" in update_data:
        planta = db.query(Enciclopedia).filter(Enciclopedia.id == update_data["planta_id"]).first()
        if not planta:
            raise AppException(404, "La planta indicada no existe en la enciclopedia")
        bitacora.planta_id = planta.id

    if "anotacion" in update_data and update_data["anotacion"] is not None:
        bitacora.anotacion = update_data["anotacion"].strip()

    db.commit()
    db.refresh(bitacora)

    return {
        "id": bitacora.id,
        "planta_id": bitacora.planta_id,
        "anotacion": bitacora.anotacion,
        "fecha_registro": bitacora.fecha_registro.isoformat() + "Z",
    }


def delete_bitacora(db: Session, bitacora_id: int, usuario_id: int) -> None:
    bitacora = db.query(Bitacora).filter(Bitacora.id == bitacora_id).first()
    if not bitacora:
        raise AppException(404, "Anotación de bitácora no encontrada")
    if bitacora.usuario_id != usuario_id:
        raise AppException(403, "No tienes permiso para eliminar esta anotación")

    db.delete(bitacora)
    db.commit()
