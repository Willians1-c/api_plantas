from sqlalchemy import or_
from sqlalchemy.orm import Session, joinedload, selectinload
from app.modules.auth.models import Login, Usuario
from app.modules.publicaciones.models import Comentario
from app.modules.usuarios.models import Notificacion
from app.modules.usuarios.schemas import TokenFcmRequest, UsuarioPatchRequest
from app.core.exceptions import AppException
from app.core.utils import ensure_non_empty_patch


def update_fcm_token(db: Session, usuario_id: int, payload: TokenFcmRequest) -> dict:
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise AppException(404, "Usuario no encontrado")

    token_fcm = payload.token_fcm.strip()
    if not token_fcm:
        raise AppException(422, "El token FCM no puede estar vacío")

    usuario.token_fcm = token_fcm
    db.commit()

    return {"registrado": True}


def get_usuario_profile(db: Session, usuario_id: int) -> dict:
    usuario = (
        db.query(Usuario)
        .options(joinedload(Usuario.login))
        .filter(Usuario.id == usuario_id)
        .first()
    )
    if not usuario:
        raise AppException(404, "Usuario no encontrado")

    return {
        "id": usuario.id,
        "nombre": usuario.login.nombre,
        "nombre_usuario": usuario.nombre_usuario,
        "biografia": usuario.biografia,
        "foto_perfil": usuario.foto_perfil,
    }


def update_usuario_profile(db: Session, usuario_id: int, payload: UsuarioPatchRequest) -> dict:
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise AppException(404, "Usuario no encontrado")

    update_data = payload.model_dump(exclude_unset=True)
    ensure_non_empty_patch(update_data)

    if "nombre_usuario" in update_data and update_data["nombre_usuario"] is not None:
        nuevo_username = update_data["nombre_usuario"].strip()
        existente = (
            db.query(Usuario)
            .filter(Usuario.nombre_usuario == nuevo_username, Usuario.id != usuario_id)
            .first()
        )
        if existente:
            raise AppException(409, "El nombre de usuario ya está en uso")
        usuario.nombre_usuario = nuevo_username

    if "biografia" in update_data:
        usuario.biografia = update_data["biografia"]

    if "foto_perfil" in update_data:
        usuario.foto_perfil = update_data["foto_perfil"]

    db.commit()
    db.refresh(usuario)

    return {
        "id": usuario.id,
        "nombre_usuario": usuario.nombre_usuario,
        "biografia": usuario.biografia,
        "foto_perfil": usuario.foto_perfil,
    }


def list_user_notifications(db: Session, usuario_id: int) -> list[dict]:
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise AppException(404, "Usuario no encontrado")

    notificaciones = (
        db.query(Notificacion)
        .options(
            joinedload(Notificacion.comentario)
            .joinedload(Comentario.usuario)
            .joinedload(Usuario.login)
        )
        .filter(Notificacion.usuario_id == usuario_id)
        .order_by(Notificacion.fecha_notificacion.desc())
        .all()
    )

    data = []
    for notificacion in notificaciones:
        autor = notificacion.comentario.usuario
        data.append(
            {
                "id": notificacion.id,
                "comentario_id": notificacion.comentario_id,
                "leida": notificacion.leida,
                "fecha_notificacion": notificacion.fecha_notificacion.isoformat() + "Z",
                "mensaje": f"{autor.nombre_usuario} comentó tu publicación.",
                "autor_comentario": autor.nombre_usuario,
            }
        )

    return data


def list_all_users_admin(db: Session, page: int, limit: int, buscar: str | None = None) -> dict:
    query = db.query(Login).options(selectinload(Login.usuario)).filter(Login.rol == "usuario")

    if buscar:
        patron = f"%{buscar.strip()}%"
        query = query.outerjoin(Usuario, Usuario.login_id == Login.id).filter(
            or_(
                Login.nombre.ilike(patron),
                Login.correo.ilike(patron),
                Usuario.nombre_usuario.ilike(patron),
            )
        )

    total = query.count()
    registros = (
        query.order_by(Login.fecha_registro.desc())
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    data = [
        {
            "id": reg.usuario.id if reg.usuario else reg.id,
            "nombre": reg.nombre,
            "nombre_usuario": reg.usuario.nombre_usuario if reg.usuario else None,
            "correo": reg.correo,
            "rol": reg.rol,
            "fecha_registro": reg.fecha_registro.isoformat() + "Z",
        }
        for reg in registros
    ]

    return {
        "pagination": {"page": page, "limit": limit, "total": total},
        "data": data,
    }
