from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class PaisBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    codigo: str = Field(..., min_length=2, max_length=20)


class PaisCreateSchema(PaisBase):
    pass


class PaisUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=100)
    codigo: str | None = Field(default=None, min_length=2, max_length=20)
    activo: bool | None = None


class PaisViewSchema(PaisBase):
    id: UUID
    activo: bool = True
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class PaisListViewSchema(BaseModel):
    paises: list[PaisViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
