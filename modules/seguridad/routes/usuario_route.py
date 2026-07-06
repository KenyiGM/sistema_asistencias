from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.rol_depend import get_current_user
from core.depends.roles_permitidos import AdminDep, AllRolesDep

from modules.seguridad.schemas.usuario_schema import (
    UsuarioCreateSchema,
    UsuarioListViewSchema,
    UsuarioUpdateSchema,
    UsuarioViewSchema,
)

from modules.seguridad.services.usuario_service import UsuarioService

usuario_route = APIRouter(prefix="/usuarios", tags=["usuarios"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_usuario_service(session: SessionDep) -> UsuarioService:
    return UsuarioService(session)


ServiceDep = Annotated[UsuarioService, Depends(get_usuario_service)]


@usuario_route.get("/")
def obtener_todos_los_usuarios(
    service: ServiceDep,
    depend: AdminDep,
) -> list[UsuarioViewSchema]:
    return service.get_all_usuarios()


@usuario_route.get("/me")
def obtener_usuario_actual(
    service: ServiceDep,
    depend: AllRolesDep,
    usuario: Annotated[UsuarioViewSchema, Depends(get_current_user)],
) -> UsuarioViewSchema:
    return service.get_usuario_by_id(usuario.id)


@usuario_route.get("/filtros")
def obtener_usuarios(
    service: ServiceDep,
    depend: AdminDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> UsuarioListViewSchema:
    usuarios, page, total_page = service.get_all_filters_usuarios(
        offset=offset,
        order_by=order_by,
        limit=limit,
        search=search,
    )
    return UsuarioListViewSchema(
        usuarios=usuarios,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@usuario_route.post("/")
def crear_usuario(
    usuario: UsuarioCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> UsuarioViewSchema:
    return service.create_usuario(usuario)


@usuario_route.get("/{usuario_id}")
def obtener_usuario_por_id(
    usuario_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> UsuarioViewSchema:
    return service.get_usuario_by_id(usuario_id)


@usuario_route.put("/{usuario_id}")
def actualizar_usuario(
    usuario_id: UUID,
    usuario_actualizado: UsuarioUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> UsuarioViewSchema:
    return service.update_usuario(usuario_id, usuario_actualizado)


@usuario_route.patch("/{usuario_id}/status")
def activar_usuario(
    usuario_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> UsuarioViewSchema:
    return service.change_usuario_status(usuario_id)
