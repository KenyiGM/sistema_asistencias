from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class CargoBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    area_id: UUID


class CargoCreateSchema(CargoBase):
    pass


class CargoUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=100)
    area_id: UUID | None = None


class CargoViewSchema(CargoBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class CargoListViewSchema(BaseModel):
    cargos: list[CargoViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
