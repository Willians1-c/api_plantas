from pydantic import BaseModel, Field


class PlantaCreateRequest(BaseModel):
    nombre_comun: str = Field(..., min_length=2, max_length=45)
    nombre_cientifico: str = Field(..., min_length=2, max_length=150)
    imagen: str | None = Field(default=None, max_length=500)
    habitat: str | None = Field(default=None, max_length=45)
    descripcion: str = Field(..., min_length=5)
    recomendaciones: str | None = None
    categorias_ids: list[int] = Field(default_factory=list)


class PlantaPatchRequest(BaseModel):
    nombre_comun: str | None = Field(default=None, min_length=2, max_length=45)
    nombre_cientifico: str | None = Field(default=None, min_length=2, max_length=150)
    imagen: str | None = Field(default=None, max_length=500)
    habitat: str | None = Field(default=None, max_length=45)
    descripcion: str | None = Field(default=None, min_length=5)
    recomendaciones: str | None = None
    categorias_ids: list[int] | None = None
