from modules.asistencia.schemas.marcacion_schema import MarcacionViewSchema
from datetime import date, datetime, time
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from core.http.pagination_schema import PaginationBase
from modules.asistencia.schemas.estado_asistencia_schema import (
    EstadoAsistenciaViewSchema,
)
from modules.asistencia.schemas.tardanza_schema import TardanzaViewSchema


class AsistenciaBase(BaseModel):
    colaborador_id: UUID
    fecha: date


class AsistenciaCreateSchema(AsistenciaBase):
    pass


class AsistenciaUpdateSchema(BaseModel):
    colaborador_id: UUID | None = None
    fecha: date | None = None
    hora_entrada: time | None = None
    hora_salida: time | None = None
    estado_asistencia_id: UUID | None = None
    tardanza_id: UUID | None = None


class AsistenciaViewSchema(AsistenciaBase):
    id: UUID
    hora_entrada: time | None
    hora_salida: time | None
    estado_asistencia_id: UUID | None
    tardanza_id: UUID | None
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    estado_asistencia: EstadoAsistenciaViewSchema | None
    tardanza: TardanzaViewSchema | None
    marcaciones: list[MarcacionViewSchema] | None

    model_config = ConfigDict(from_attributes=True)


class AsistenciaListViewSchema(BaseModel):
    asistencias: list[AsistenciaViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
