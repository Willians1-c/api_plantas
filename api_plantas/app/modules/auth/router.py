from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.modules.auth.schemas import RegisterRequest, LoginRequest
from app.modules.auth import service

router = APIRouter(prefix="/auth", tags=["1. Autenticación"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    data = service.register_user(db, payload)
    return {
        "status": "success",
        "message": "Usuario registrado correctamente",
        "data": data,
    }


@router.post("/login", status_code=status.HTTP_200_OK)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    data = service.authenticate_user(db, payload)
    return {
        "status": "success",
        "message": "Inicio de sesión exitoso",
        "data": data,
    }
