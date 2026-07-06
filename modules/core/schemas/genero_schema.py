from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class GeneroBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    codigo: str = Field(..., min_length=2, max_length=20)
    descripcion: str | None = Field(default=None, max_length=255)


class GeneroCreateSchema(GeneroBase):
    pass


class GeneroUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=50)
    codigo: str | None = Field(default=None, min_length=2, max_length=20)
    descripcion: str | None = Field(default=None, max_length=255)
    activo: bool | None = None


class GeneroViewSchema(GeneroBase):
    id: UUID
    activo: bool = True
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class GeneroListViewSchema(BaseModel):
    generos: list[GeneroViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
