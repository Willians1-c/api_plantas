from pydantic import BaseModel, Field


class BitacoraCreateRequest(BaseModel):
    planta_id: int = Field(..., ge=1)
    anotacion: str = Field(..., min_length=1)


class BitacoraPatchRequest(BaseModel):
    planta_id: int = Field(default=None, ge=1)
    anotacion: str | None = Field(default=None, min_length=1)
