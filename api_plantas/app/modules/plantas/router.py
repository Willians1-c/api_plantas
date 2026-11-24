from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_admin
from app.modules.plantas.schemas import PlantaCreateRequest, PlantaPatchRequest
from app.modules.plantas import service

router = APIRouter(prefix="/plantas", tags=["3. Enciclopedia y Categorías"])


@router.get("", status_code=status.HTTP_200_OK)
def get_plantas(
    categoria: int | None = Query(default=None),
    buscar: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=50),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    result = service.list_plantas(
        db,
        page=page,
        limit=limit,
        categoria_id=categoria,
        buscar=buscar,
    )
    return {
        "status": "success",
        "pagination": result["pagination"],
        "data": result["data"],
    }


@router.get("/{id}", status_code=status.HTTP_200_OK)
def get_planta(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    data = service.get_planta_detail(db, id)
    return {"status": "success", "data": data}


@router.post("", status_code=status.HTTP_201_CREATED)
def post_planta(
    payload: PlantaCreateRequest,
    db: Session = Depends(get_db),
    _: dict = Depends(require_admin),
):
    data = service.create_planta(db, payload)
    return {
        "status": "success",
        "message": "Planta agregada correctamente a la enciclopedia",
        "data": data,
    }


@router.patch("/{id}", status_code=status.HTTP_200_OK)
def patch_planta(
    id: int,
    payload: PlantaPatchRequest,
    db: Session = Depends(get_db),
    admin_user: dict = Depends(require_admin),
):
    data = service.update_planta(db, id, payload)
    return {
        "status": "success",
        "message": "Planta actualizada correctamente",
        "data": data,
    }


@router.delete("/{id}", status_code=status.HTTP_200_OK)
def delete_planta(
    id: int,
    db: Session = Depends(get_db),
    admin_user: dict = Depends(require_admin),
):
    service.delete_planta(db, id)
    return {
        "status": "success",
        "message": "Planta eliminada correctamente",
    }
