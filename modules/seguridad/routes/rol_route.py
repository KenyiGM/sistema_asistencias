from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from databases.database import get_session
from core.depends.roles_permitidos import AdminDep

from modules.seguridad.repositories.rol_repository import RolRepository
from modules.seguridad.schemas.rol_schema import (
    RolCreateSchema,
    RolListViewSchema,
    RolUpdateSchema,
    RolViewSchema,
)
from modules.seguridad.services.rol_service import RolService

rol_route = APIRouter(prefix="/roles", tags=["roles"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_rol_service(session: SessionDep) -> RolService:
    return RolService(RolRepository(session))


ServiceDep = Annotated[RolService, Depends(get_rol_service)]


@rol_route.get("/")
def obtener_todos_los_roles(
    service: ServiceDep,
    depend: AdminDep,
) -> list[RolViewSchema]:
    return service.get_all_roles()


@rol_route.get("/filtros")
def obtener_roles(
    service: ServiceDep,
    depend: AdminDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> RolListViewSchema:
    roles, page, total_page = service.get_all_filters_roles(
        offset=offset,
        order_by=order_by,
        limit=limit,
        search=search,
    )
    return RolListViewSchema(
        roles=roles,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@rol_route.post("/")
def crear_rol(
    rol: RolCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> RolViewSchema:
    return service.create_rol(rol)


@rol_route.get("/{rol_id}")
def obtener_rol_por_id(
    rol_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> RolViewSchema:
    return service.get_rol_by_id(rol_id)


@rol_route.put("/{rol_id}")
def actualizar_rol(
    rol_id: UUID,
    rol_actualizado: RolUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> RolViewSchema:
    return service.update_rol(rol_id, rol_actualizado)


@rol_route.patch("/{rol_id}/status")
def activar_rol(
    rol_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> RolViewSchema:
    return service.change_rol_status(rol_id)
