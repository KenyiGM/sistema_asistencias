from pydantic import BaseModel, EmailStr, Field, ConfigDict, field_validator
from uuid import UUID
from datetime import date, datetime
from core.http.pagination_schema import PaginationBase


class ColaboradorBase(BaseModel):
    codigo: str = Field(..., min_length=1, max_length=50)
    nombre: str = Field(..., min_length=3, max_length=100)
    apellido: str = Field(..., min_length=3, max_length=100)
    fecha_nacimiento: date
    correo: EmailStr = Field(..., min_length=5, max_length=100)
    telefono: str | None = Field(default=None, min_length=6, max_length=20)
    dni: str = Field(..., min_length=7, max_length=20)
    cargo_id: UUID
    genero_id: UUID
    estado_civil_id: UUID
    lugar_nacimiento_id: UUID

    @field_validator("dni")
    @classmethod
    def validar_dni(cls, value):
        if value is None:
            return value
        if not value.isnumeric():
            raise ValueError("El DNI debe contener solo números")
        if len(value) <= 7:
            raise ValueError("El DNI debe tener 8 dígitos")
        return value

    @field_validator("telefono")
    @classmethod
    def validar_telefono(cls, value):
        if value is None:
            return value
        if not value.isnumeric():
            raise ValueError("El Telefono debe contener solo números")
        if len(value) <= 6:
            raise ValueError("El Telefono debe tener 6 dígitos")
        return value


class ColaboradorCreateSchema(ColaboradorBase):
    pass


class ColaboradorUpdateSchema(BaseModel):
    codigo: str | None = Field(default=None, min_length=1, max_length=50)
    nombre: str | None = Field(default=None, min_length=3, max_length=100)
    apellido: str | None = Field(default=None, min_length=3, max_length=100)
    fecha_nacimiento: date | None = None
    correo: EmailStr | None = Field(default=None, min_length=5, max_length=100)
    telefono: str | None = Field(default=None, min_length=6, max_length=20)
    dni: str | None = Field(default=None, min_length=7, max_length=20)
    cargo_id: UUID | None = None
    genero_id: UUID | None = None
    estado_civil_id: UUID | None = None
    lugar_nacimiento_id: UUID | None = None

    @field_validator("dni")
    @classmethod
    def validar_dni(cls, value):
        if value is None:
            return value
        if not value.isnumeric():
            raise ValueError("El DNI debe contener solo números")
        if len(value) <= 7:
            raise ValueError("El DNI debe tener 8 dígitos")
        return value

    @field_validator("telefono")
    @classmethod
    def validar_telefono(cls, value):
        if value is None:
            return value
        if not value.isnumeric():
            raise ValueError("El Telefono debe contener solo números")
        if len(value) <= 6:
            raise ValueError("El Telefono debe tener 6 dígitos")
        return value


class ColaboradorViewSchema(ColaboradorBase):
    id: UUID
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    creado_por: UUID | None = None
    actualizado_por: UUID | None = None
    model_config = ConfigDict(from_attributes=True)


class ColaboradorListViewSchema(BaseModel):
    colaboradores: list[ColaboradorViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
