from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=60)
    correo: EmailStr = Field(..., max_length=150)
    contrasena: str = Field(..., min_length=6, max_length=100)
    nombre_usuario: str = Field(..., min_length=3, max_length=60)


class LoginRequest(BaseModel):
    correo: EmailStr = Field(..., max_length=150)
    contrasena: str = Field(..., min_length=1)
