from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from core.http.pagination_schema import PaginationBase


class MarcacionBase(BaseModel):
    hora_marcado: datetime
    colaborador_id: UUID
    tipo_marcacion_id: UUID
    asistencia_id: UUID


class MarcacionCreateSchema(MarcacionBase):
    pass


class MarcacionUpdateSchema(BaseModel):
    hora_marcado: datetime | None = None
    colaborador_id: UUID | None = None
    tipo_marcacion_id: UUID | None = None
    asistencia_id: UUID | None = None


class MarcacionViewSchema(MarcacionBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class MarcacionListViewSchema(BaseModel):
    marcaciones: list[MarcacionViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
