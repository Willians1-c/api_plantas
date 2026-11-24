import jwt
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.security import decode_access_token
from app.core.exceptions import AppException

security_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security_scheme),
) -> dict:
    if not credentials:
        raise AppException(401, "Token de autenticación requerido")
    try:
        payload = decode_access_token(credentials.credentials)
        return payload  # Contiene: login_id, usuario_id, rol
    except jwt.ExpiredSignatureError:
        raise AppException(401, "El token de autenticación ha expirado")
    except jwt.InvalidTokenError:
        raise AppException(401, "Token de autenticación inválido")


def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user.get("rol") != "admin":
        raise AppException(403, "Acceso denegado. Se requiere rol de administrador")
    return current_user


def require_usuario_profile(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user.get("usuario_id") is None:
        raise AppException(403, "Esta acción requiere un perfil de usuario de la aplicación móvil")
    return current_user


def assert_owner(current_user: dict, target_usuario_id: int) -> None:
    if current_user.get("usuario_id") != target_usuario_id:
        raise AppException(403, "No tienes permiso para acceder o modificar recursos de otro usuario")
