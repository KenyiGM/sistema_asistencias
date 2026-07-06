from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class CiudadBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    codigo_postal: str = Field(..., min_length=1, max_length=20)
    departamento_id: UUID


class CiudadCreateSchema(CiudadBase):
    pass


class CiudadUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=100)
    codigo_postal: str | None = Field(default=None, min_length=1, max_length=20)
    departamento_id: UUID | None = None


class CiudadViewSchema(CiudadBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class CiudadListViewSchema(BaseModel):
    ciudades: list[CiudadViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
