from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_usuario_profile
from app.modules.publicaciones.schemas import (
    PublicacionCreateRequest,
    PublicacionPatchRequest,
    ComentarioCreateRequest,
)
from app.modules.publicaciones import service

router = APIRouter(prefix="/publicaciones", tags=["5. Comunidad (Publicaciones y Comentarios)"])


@router.get("", status_code=status.HTTP_200_OK)
def get_publicaciones(
    usuario_id: int | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=50),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    result = service.list_publicaciones(db, page=page, limit=limit, usuario_id=usuario_id)
    return {
        "status": "success",
        "pagination": result["pagination"],
        "data": result["data"],
    }


@router.post("", status_code=status.HTTP_201_CREATED)
def post_publicacion(
    payload: PublicacionCreateRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    data = service.create_publicacion(db, usuario_id=current_user["usuario_id"], payload=payload)
    return {
        "status": "success",
        "message": "Publicación creada correctamente",
        "data": data,
    }


@router.patch("/{id}", status_code=status.HTTP_200_OK)
def patch_publicacion(
    id: int,
    payload: PublicacionPatchRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    data = service.update_publicacion(
        db,
        publicacion_id=id,
        usuario_id=current_user["usuario_id"],
        payload=payload,
    )
    return {
        "status": "success",
        "message": "Publicación actualizada correctamente",
        "data": data,
    }


@router.delete("/{id}", status_code=status.HTTP_200_OK)
def delete_publicacion(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    service.delete_publicacion(db, publicacion_id=id, usuario_id=current_user["usuario_id"])
    return {
        "status": "success",
        "message": "Publicación eliminada correctamente",
    }


@router.get("/{id}/comentarios", status_code=status.HTTP_200_OK)
def get_comentarios(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    data = service.list_comentarios(db, publicacion_id=id)
    return {"status": "success", "data": data}


@router.post("/{id}/comentarios", status_code=status.HTTP_201_CREATED)
def post_comentario(
    id: int,
    payload: ComentarioCreateRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    data = service.create_comentario(
        db,
        publicacion_id=id,
        usuario_id=current_user["usuario_id"],
        payload=payload,
    )
    return {
        "status": "success",
        "message": "Comentario publicado correctamente",
        "data": data,
    }
