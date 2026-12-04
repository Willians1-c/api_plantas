from pydantic import BaseModel, Field


class PublicacionCreateRequest(BaseModel):
    contenido: str = Field(..., min_length=3)
    foto_publicacion: str | None = Field(default=None, max_length=3000)


class PublicacionPatchRequest(BaseModel):
    contenido: str | None = Field(default=None, min_length=3)
    foto_publicacion: str | None = Field(default=None, max_length=3000)


class ComentarioCreateRequest(BaseModel):
    comentario: str = Field(..., min_length=1, max_length=500)
