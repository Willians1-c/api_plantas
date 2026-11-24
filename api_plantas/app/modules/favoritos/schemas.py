from pydantic import BaseModel, Field


class FavoritoCreateRequest(BaseModel):
    planta_id: int = Field(..., ge=1)
