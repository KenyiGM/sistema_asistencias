from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class TardanzaBase(BaseModel):
    colaborador_id: UUID
    marcacion_id: UUID
    fecha_sucedido: date
    minutos: int = Field(default=0, ge=0)
    justificada: bool = False
    observacion: str | None = Field(default=None, max_length=255)


class TardanzaCreateSchema(TardanzaBase):
    pass


class TardanzaUpdateSchema(BaseModel):
    colaborador_id: UUID | None = None
    marcacion_id: UUID | None = None
    fecha_sucedido: date | None = None
    minutos: int | None = Field(default=None, ge=0)
    justificada: bool | None = None
    observacion: str | None = Field(default=None, max_length=255)


class TardanzaViewSchema(TardanzaBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class TardanzaListViewSchema(BaseModel):
    tardanzas: list[TardanzaViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)


class JustificarTardanzaSchema(BaseModel):
    justificacion: str = Field(..., min_length=1, max_length=255)
