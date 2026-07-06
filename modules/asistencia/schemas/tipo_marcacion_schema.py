from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class TipoMarcacionBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=255)


class TipoMarcacionCreateSchema(TipoMarcacionBase):
    pass


class TipoMarcacionUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=255)


class TipoMarcacionViewSchema(TipoMarcacionBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class TipoMarcacionListViewSchema(BaseModel):
    tipo_marcaciones: list[TipoMarcacionViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
