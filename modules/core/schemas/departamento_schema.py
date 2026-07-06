from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class DepartamentoBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    codigo: str = Field(..., min_length=3, max_length=50)
    pais_id: UUID


class DepartamentoCreateSchema(DepartamentoBase):
    pass


class DepartamentoUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=100)
    codigo: str | None = Field(default=None, min_length=3, max_length=50)
    pais_id: UUID | None = None


class DepartamentoViewSchema(DepartamentoBase):
    id: UUID
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class DepartamentoListViewSchema(BaseModel):
    departamentos: list[DepartamentoViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
