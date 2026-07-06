from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class HorarioBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=255)


class HorarioCreateSchema(HorarioBase):
    pass


class HorarioUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=255)


class HorarioViewSchema(HorarioBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class HorarioListViewSchema(BaseModel):
    horarios: list[HorarioViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
