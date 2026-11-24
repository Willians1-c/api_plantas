from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_usuario_profile, assert_owner
from app.modules.bitacoras.schemas import BitacoraCreateRequest, BitacoraPatchRequest
from app.modules.bitacoras import service

router = APIRouter(tags=["6. Bitácora Personal"])


@router.get("/usuarios/{id}/bitacoras", status_code=status.HTTP_200_OK)
def get_user_bitacoras(
    id: int,
    planta_id: int | None = Query(default=None),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    assert_owner(current_user, id)
    data = service.list_bitacoras(db, usuario_id=id, planta_id=planta_id)
    return {"status": "success", "data": data}


@router.post("/bitacoras", status_code=status.HTTP_201_CREATED)
def post_bitacora(
    payload: BitacoraCreateRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    data = service.create_bitacora(db, usuario_id=current_user["usuario_id"], payload=payload)
    return {
        "status": "success",
        "message": "Anotación guardada en la bitácora",
        "data": data,
    }


@router.patch("/bitacoras/{id}", status_code=status.HTTP_200_OK)
def patch_bitacora(
    id: int,
    payload: BitacoraPatchRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    data = service.update_bitacora(
        db,
        bitacora_id=id,
        usuario_id=current_user["usuario_id"],
        payload=payload,
    )
    return {
        "status": "success",
        "message": "Anotación actualizada correctamente",
        "data": data,
    }


@router.delete("/bitacoras/{id}", status_code=status.HTTP_200_OK)
def delete_bitacora(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_usuario_profile),
):
    service.delete_bitacora(db, bitacora_id=id, usuario_id=current_user["usuario_id"])
    return {
        "status": "success",
        "message": "Anotación eliminada correctamente",
    }
