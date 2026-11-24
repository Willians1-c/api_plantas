from sqlalchemy.orm import Session
from app.modules.auth.models import Login, Usuario
from app.modules.auth.schemas import RegisterRequest, LoginRequest
from app.core.security import hash_password, verify_password, create_access_token
from app.core.exceptions import AppException


def register_user(db: Session, payload: RegisterRequest) -> dict:
    correo_normalizado = payload.correo.strip().lower()
    username_normalizado = payload.nombre_usuario.strip()

    if db.query(Login).filter(Login.correo == correo_normalizado).first():
        raise AppException(409, "El correo electrónico ya está registrado")

    if db.query(Usuario).filter(Usuario.nombre_usuario == username_normalizado).first():
        raise AppException(409, "El nombre de usuario ya está en uso")

    nuevo_login = Login(
        nombre=payload.nombre.strip(),
        correo=correo_normalizado,
        password=hash_password(payload.contrasena),
        rol="usuario",
    )
    db.add(nuevo_login)
    db.flush()

    nuevo_usuario = Usuario(
        login_id=nuevo_login.id,
        nombre_usuario=username_normalizado,
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)

    return {
        "usuario_id": nuevo_usuario.id,
        "nombre": nuevo_login.nombre,
        "correo": nuevo_login.correo,
        "nombre_usuario": nuevo_usuario.nombre_usuario,
        "rol": nuevo_login.rol,
    }


def authenticate_user(db: Session, payload: LoginRequest) -> dict:
    correo_normalizado = payload.correo.strip().lower()
    login = db.query(Login).filter(Login.correo == correo_normalizado).first()

    if not login or not verify_password(payload.contrasena, login.password):
        raise AppException(401, "Credenciales inválidas")

    usuario_id = login.usuario.id if login.usuario else None
    nombre_usuario = login.usuario.nombre_usuario if login.usuario else None

    token = create_access_token(
        {
            "login_id": login.id,
            "usuario_id": usuario_id,
            "rol": login.rol,
        }
    )

    return {
        "token": token,
        "usuario_id": usuario_id,
        "nombre": login.nombre,
        "nombre_usuario": nombre_usuario,
        "rol": login.rol,
    }
