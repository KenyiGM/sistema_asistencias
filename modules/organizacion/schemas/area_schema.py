from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class AreaBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    sede_id: UUID


class AreaCreateSchema(AreaBase):
    pass


class AreaUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=100)
    sede_id: UUID | None = None


class AreaViewSchema(AreaBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class AreaListViewSchema(BaseModel):
    areas: list[AreaViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
