import logging

from sqlalchemy import func
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, joinedload
from app.modules.publicaciones.models import Publicacion, Comentario
from app.modules.auth.models import Usuario
from app.modules.usuarios.models import Notificacion
from app.modules.publicaciones.schemas import (
    PublicacionCreateRequest,
    PublicacionPatchRequest,
    ComentarioCreateRequest,
)
from app.core.exceptions import AppException
from app.core.notifications import send_push_notification
from app.core.utils import ensure_non_empty_patch

logger = logging.getLogger("api_plantas.publicaciones")


def list_publicaciones(
    db: Session,
    page: int,
    limit: int,
    usuario_id: int | None = None,
) -> dict:
    query = db.query(Publicacion).options(joinedload(Publicacion.usuario))

    if usuario_id is not None:
        query = query.filter(Publicacion.usuario_id == usuario_id)

    total = query.count()
    publicaciones = (
        query.order_by(Publicacion.fecha_publicacion.desc())
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    pub_ids = [p.id for p in publicaciones]
    counts_map: dict[int, int] = {}
    if pub_ids:
        rows = (
            db.query(Comentario.publicacion_id, func.count(Comentario.id))
            .filter(Comentario.publicacion_id.in_(pub_ids))
            .group_by(Comentario.publicacion_id)
            .all()
        )
        counts_map = {pub_id: count for pub_id, count in rows}

    data = [
        {
            "id": p.id,
            "usuario": {
                "id": p.usuario.id,
                "nombre_usuario": p.usuario.nombre_usuario,
                "foto_perfil": p.usuario.foto_perfil,
            },
            "contenido": p.contenido,
            "foto_publicacion": p.foto_publicacion,
            "total_comentarios": counts_map.get(p.id, 0),
            "fecha_publicacion": p.fecha_publicacion.isoformat() + "Z",
        }
        for p in publicaciones
    ]

    return {
        "pagination": {"page": page, "limit": limit, "total": total},
        "data": data,
    }


def create_publicacion(db: Session, usuario_id: int, payload: PublicacionCreateRequest) -> dict:
    nueva = Publicacion(
        usuario_id=usuario_id,
        contenido=payload.contenido.strip(),
        foto_publicacion=payload.foto_publicacion,
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)

    return {
        "id": nueva.id,
        "usuario_id": nueva.usuario_id,
        "contenido": nueva.contenido,
        "foto_publicacion": nueva.foto_publicacion,
        "fecha_publicacion": nueva.fecha_publicacion.isoformat() + "Z",
    }


def update_publicacion(
    db: Session,
    publicacion_id: int,
    usuario_id: int,
    payload: PublicacionPatchRequest,
) -> dict:
    publicacion = db.query(Publicacion).filter(Publicacion.id == publicacion_id).first()
    if not publicacion:
        raise AppException(404, "Publicación no encontrada")
    if publicacion.usuario_id != usuario_id:
        raise AppException(403, "Solo el autor puede editar esta publicación")

    update_data = payload.model_dump(exclude_unset=True)
    ensure_non_empty_patch(update_data)

    if "contenido" in update_data and update_data["contenido"] is not None:
        publicacion.contenido = update_data["contenido"].strip()
    if "foto_publicacion" in update_data:
        publicacion.foto_publicacion = update_data["foto_publicacion"]

    db.commit()
    db.refresh(publicacion)

    return {
        "id": publicacion.id,
        "contenido": publicacion.contenido,
        "foto_publicacion": publicacion.foto_publicacion,
    }


def delete_publicacion(db: Session, publicacion_id: int, usuario_id: int) -> None:
    publicacion = db.query(Publicacion).filter(Publicacion.id == publicacion_id).first()
    if not publicacion:
        raise AppException(404, "Publicación no encontrada")
    if publicacion.usuario_id != usuario_id:
        raise AppException(403, "Solo el autor puede eliminar esta publicación")

    db.delete(publicacion)
    db.commit()


def list_comentarios(db: Session, publicacion_id: int) -> list[dict]:
    publicacion = db.query(Publicacion).filter(Publicacion.id == publicacion_id).first()
    if not publicacion:
        raise AppException(404, "Publicación no encontrada")

    comentarios = (
        db.query(Comentario)
        .options(joinedload(Comentario.usuario))
        .filter(Comentario.publicacion_id == publicacion_id)
        .order_by(Comentario.fecha_comentario.asc())
        .all()
    )

    return [
        {
            "id": c.id,
            "id_publicacion": c.publicacion_id,
            "id_usuario": c.usuario_id,
            "usuario": {
                "id": c.usuario.id,
                "nombre_usuario": c.usuario.nombre_usuario,
                "foto_perfil": c.usuario.foto_perfil,
            },
            "comentario": c.comentario,
            "fecha_comentario": c.fecha_comentario.isoformat() + "Z",
        }
        for c in comentarios
    ]


def create_comentario(
    db: Session,
    publicacion_id: int,
    usuario_id: int,
    payload: ComentarioCreateRequest,
) -> dict:
    publicacion = (
        db.query(Publicacion)
        .options(joinedload(Publicacion.usuario))
        .filter(Publicacion.id == publicacion_id)
        .first()
    )
    if not publicacion:
        raise AppException(404, "Publicación no encontrada")

    autor_comentario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not autor_comentario:
        raise AppException(404, "Usuario no encontrado")

    nuevo_comentario = Comentario(
        publicacion_id=publicacion_id,
        usuario_id=usuario_id,
        comentario=payload.comentario.strip(),
    )
    db.add(nuevo_comentario)

    if publicacion.usuario_id != usuario_id:
        notificacion = Notificacion(
            usuario_id=publicacion.usuario_id,
            comentario=nuevo_comentario,
            leida=False,
        )
        db.add(notificacion)

    token_fcm = publicacion.usuario.token_fcm
    nombre_usuario = autor_comentario.nombre_usuario
    db.commit()
    db.refresh(nuevo_comentario)

    if publicacion.usuario_id != usuario_id and token_fcm:
        resultado_push = send_push_notification(
            device_token=token_fcm,
            title="Nuevo comentario",
            body=f"{nombre_usuario} ha comentado tu publicación.",
            data={"id_publicacion": str(publicacion_id)},
        )
        if resultado_push == "invalid_token":
            try:
                (
                    db.query(Usuario)
                    .filter(Usuario.id == publicacion.usuario_id, Usuario.token_fcm == token_fcm)
                    .update({Usuario.token_fcm: None}, synchronize_session=False)
                )
                db.commit()
            except SQLAlchemyError:
                db.rollback()
                logger.exception("No se pudo eliminar un token FCM inválido")

    return {
        "id": nuevo_comentario.id,
        "id_publicacion": nuevo_comentario.publicacion_id,
        "id_usuario": nuevo_comentario.usuario_id,
        "comentario": nuevo_comentario.comentario,
        "fecha_comentario": nuevo_comentario.fecha_comentario.isoformat() + "Z",
    }
