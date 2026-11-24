from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_usuario_profile, assert_owner
from app.modules.favoritos.schemas import FavoritoCreateRequest
from app.modules.favoritos import service

router = APIRouter(tags=["4. Favoritos"])


@router.get("/usuarios/{id}/favoritos", status_code=status.HTTP_200_OK)
def get_user_favoritos(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    assert_owner(current_user, id)
    data = service.list_user_favoritos(db, id)
    return {"status": "success", "data": data}


@router.post("/favoritos", status_code=status.HTTP_201_CREATED)
def post_favorito(
    payload: FavoritoCreateRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    data = service.add_favorito(db, usuario_id=current_user["usuario_id"], planta_id=payload.planta_id)
    return {
        "status": "success",
        "message": "Planta agregada a favoritos",
        "data": data,
    }


@router.delete("/favoritos/{planta_id}", status_code=status.HTTP_200_OK)
def delete_favorito(
    planta_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    service.remove_favorito(db, usuario_id=current_user["usuario_id"], planta_id=planta_id)
    return {
        "status": "success",
        "message": "Planta eliminada de favoritos",
    }
