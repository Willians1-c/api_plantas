from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_admin, require_usuario_profile, assert_owner
from app.modules.usuarios.schemas import TokenFcmRequest, UsuarioPatchRequest
from app.modules.usuarios import service

router = APIRouter(tags=["2. Perfil y Notificaciones"])
admin_router = APIRouter(prefix="/admin", tags=["7. Gestión de Usuarios (Admin)"])


@router.post("/usuarios/token-fcm", status_code=status.HTTP_200_OK)
def post_fcm_token(
    payload: TokenFcmRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    data = service.update_fcm_token(db, current_user["usuario_id"], payload)
    return {
        "status": "success",
        "message": "Token FCM actualizado correctamente",
        "data": data,
    }


@router.get("/usuarios/{id}", status_code=status.HTTP_200_OK)
def get_profile(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    data = service.get_usuario_profile(db, id)
    return {"status": "success", "data": data}


@router.patch("/usuarios/{id}", status_code=status.HTTP_200_OK)
def patch_profile(
    id: int,
    payload: UsuarioPatchRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    assert_owner(current_user, id)
    data = service.update_usuario_profile(db, id, payload)
    return {
        "status": "success",
        "message": "Perfil actualizado correctamente",
        "data": data,
    }


@router.get("/usuarios/{id}/notificaciones", status_code=status.HTTP_200_OK)
def get_notifications(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    assert_owner(current_user, id)
    data = service.list_user_notifications(db, id)
    return {"status": "success", "data": data}


@admin_router.get("/usuarios", status_code=status.HTTP_200_OK)
def get_all_users_admin(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    buscar: str | None = Query(default=None),
    db: Session = Depends(get_db),
    admin_user: dict = Depends(require_admin),
):
    result = service.list_all_users_admin(db, page=page, limit=limit, buscar=buscar)
    return {
        "status": "success",
        "pagination": result["pagination"],
        "data": result["data"],
    }
