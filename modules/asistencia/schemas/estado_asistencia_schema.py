from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class EstadoAsistenciaBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=255)


class EstadoAsistenciaCreateSchema(EstadoAsistenciaBase):
    pass


class EstadoAsistenciaUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=255)


class EstadoAsistenciaViewSchema(EstadoAsistenciaBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class EstadoAsistenciaListViewSchema(BaseModel):
    tipo_marcaciones: list[EstadoAsistenciaViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
