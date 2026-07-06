from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class EstadoCivilBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    codigo: str = Field(..., min_length=3, max_length=50)


class EstadoCivilCreateSchema(EstadoCivilBase):
    pass


class EstadoCivilUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=50)
    codigo: str | None = Field(default=None, min_length=3, max_length=50)
    activo: bool | None = None


class EstadoCivilViewSchema(EstadoCivilBase):
    id: UUID
    activo: bool = True
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class EstadoCivilListViewSchema(BaseModel):
    estados_civiles: list[EstadoCivilViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
