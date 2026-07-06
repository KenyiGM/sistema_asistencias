from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from core.http.pagination_schema import PaginationBase


class EmpresaBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    ruc: str = Field(..., min_length=11, max_length=11)

    @field_validator("ruc")
    @classmethod
    def validar_ruc(cls, value):
        if not value.isnumeric():
            raise ValueError("El Ruc debe contener solo números")
        if len(value) != 11:
            raise ValueError("El Ruc debe tener 11 dígitos")
        return value


class EmpresaCreateSchema(EmpresaBase):
    pass


class EmpresaUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=100)
    ruc: str | None = Field(default=None, min_length=11, max_length=11)

    @field_validator("ruc")
    @classmethod
    def validar_ruc(cls, value):
        if not value.isnumeric():
            raise ValueError("El Ruc debe contener solo números")
        if len(value) != 11:
            raise ValueError("El Ruc debe tener 11 dígitos")
        return value


class EmpresaViewSchema(EmpresaBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class EmpresaListViewSchema(BaseModel):
    empresas: list[EmpresaViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
