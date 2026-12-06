from pydantic import BaseModel, Field


class UsuarioPatchRequest(BaseModel):
    nombre_usuario: str | None = Field(default=None, min_length=3, max_length=60)
    biografia: str | None = Field(default=None, max_length=250)
    foto_perfil: str | None = Field(default=None, max_length=500)


class TokenFcmRequest(BaseModel):
    token_fcm: str = Field(..., min_length=1, max_length=4096)
