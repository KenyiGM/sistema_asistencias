from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class UbicacionBase(BaseModel):
    direccion: str = Field(..., min_length=5, max_length=100)
    ciudad_id: UUID


class UbicacionCreateSchema(UbicacionBase):
    pass


class UbicacionUpdateSchema(BaseModel):
    direccion: str | None = Field(default=None, min_length=5, max_length=100)
    ciudad_id: UUID | None = None


class UbicacionViewSchema(UbicacionBase):
    id: UUID
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class UbicacionListViewSchema(BaseModel):
    ubicaciones: list[UbicacionViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
