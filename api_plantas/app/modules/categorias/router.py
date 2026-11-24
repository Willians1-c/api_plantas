from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_admin
from app.modules.categorias.schemas import CategoriaCreateRequest, CategoriaPatchRequest
from app.modules.categorias import service

router = APIRouter(prefix="/categorias", tags=["3. Enciclopedia y Categorías"])


@router.get("", status_code=status.HTTP_200_OK)
def get_categorias(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    data = service.list_categorias(db)
    return {"status": "success", "data": data}


@router.post("", status_code=status.HTTP_201_CREATED)
def post_categoria(
    payload: CategoriaCreateRequest,
    db: Session = Depends(get_db),
    admin_user: dict = Depends(require_admin),
):
    data = service.create_categoria(db, payload)
    return {
        "status": "success",
        "message": "Categoría creada correctamente",
        "data": data,
    }


@router.patch("/{id}", status_code=status.HTTP_200_OK)
def patch_categoria(
    id: int,
    payload: CategoriaPatchRequest,
    db: Session = Depends(get_db),
    admin_user: dict = Depends(require_admin),
):
    data = service.update_categoria(db, id, payload)
    return {
        "status": "success",
        "message": "Categoría actualizada correctamente",
        "data": data,
    }


@router.delete("/{id}", status_code=status.HTTP_200_OK)
def delete_categoria(
    id: int,
    db: Session = Depends(get_db),
    admin_user: dict = Depends(require_admin),
):
    service.delete_categoria(db, id)
    return {
        "status": "success",
        "message": "Categoría eliminada correctamente",
    }
