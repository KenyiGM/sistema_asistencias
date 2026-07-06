from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from core.http.pagination_schema import PaginationBase


class RolBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    codigo: str = Field(..., min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=255)
    activo: bool = True


class RolCreateSchema(RolBase):
    pass


class RolUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=50)
    codigo: str | None = Field(default=None, min_length=3, max_length=50)
    descripcion: str | None = Field(default=None, max_length=255)
    activo: bool | None = None


class RolViewSchema(RolBase):
    id: UUID
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class RolListViewSchema(BaseModel):
    roles: list[RolViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
