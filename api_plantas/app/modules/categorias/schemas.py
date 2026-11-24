from pydantic import BaseModel, Field


class CategoriaCreateRequest(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=45)
    descripcion: str | None = Field(default=None, max_length=500)


class CategoriaPatchRequest(BaseModel):
    nombre: str | None = Field(default=None, min_length=2, max_length=45)
    descripcion: str | None = Field(default=None, max_length=500)
