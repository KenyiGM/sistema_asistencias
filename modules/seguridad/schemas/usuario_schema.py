from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime
from core.http.pagination_schema import PaginationBase
from modules.seguridad.schemas.rol_schema import RolViewSchema
from pydantic import Field


class UsuarioBase(BaseModel):
    username: str
    colaborador_id: UUID
    rol_id: UUID


class UsuarioCreateSchema(UsuarioBase):
    password: str = Field(..., min_length=8, max_length=255)


class UsuarioUpdateSchema(BaseModel):
    username: str | None = None
    password: str | None = Field(default=None, min_length=8, max_length=255)
    colaborador_id: UUID | None = None
    rol_id: UUID | None = None


class UsuarioViewSchema(UsuarioBase):
    id: UUID
    rol: RolViewSchema
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    model_config = ConfigDict(from_attributes=True)


class UsuarioListViewSchema(BaseModel):
    usuarios: list[UsuarioViewSchema]
    pagination: PaginationBase
    model_config = ConfigDict(from_attributes=True)
