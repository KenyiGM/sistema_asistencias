from datetime import datetime, date
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from core.http.pagination_schema import PaginationBase


class AsignacionBase(BaseModel):
    colaborador_id: UUID
    horario_id: UUID
    fecha_inicio: date
    fecha_fin: date
    es_actual: bool


class AsignacionCreateSchema(AsignacionBase):
    pass


class AsignacionUpdateSchema(BaseModel):
    colaborador_id: UUID | None = None
    horario_id: UUID | None = None
    fecha_inicio: date | None = None
    fecha_fin: date | None = None
    es_actual: bool | None = None

class AsignacionViewSchema(AsignacionBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class AsignacionListViewSchema(BaseModel):
    asignaciones: list[AsignacionViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
