from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class SedeBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    empresa_id: UUID
    ubicacion_id: UUID


class SedeCreateSchema(SedeBase):
    pass


class SedeUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=100)
    empresa_id: UUID | None = None
    ubicacion_id: UUID | None = None


class SedeViewSchema(SedeBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class SedeListViewSchema(BaseModel):
    sedes: list[SedeViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
