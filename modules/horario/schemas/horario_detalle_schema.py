from datetime import datetime, time
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class HorarioDetalleBase(BaseModel):
    horario_id: UUID
    hora_inicio: time
    hora_fin: time
    dia_semana: int = Field(..., ge=1, le=7)
    tolerancia_minutos: int = Field(default=0, ge=0)


class HorarioDetalleCreateSchema(HorarioDetalleBase):
    pass


class HorarioDetalleUpdateSchema(BaseModel):
    horario_id: UUID | None = None
    hora_inicio: time | None = None
    hora_fin: time | None = None
    dia_semana: int | None = Field(default=None, ge=1, le=7)
    tolerancia_minutos: int | None = Field(default=None, ge=0)
    cantidad_horas: int | None = Field(default=None, ge=0)


class HorarioDetalleViewSchema(HorarioDetalleBase):
    id: UUID
    cantidad_horas: int
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class HorarioDetalleListViewSchema(BaseModel):
    horario_detalles: list[HorarioDetalleViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
