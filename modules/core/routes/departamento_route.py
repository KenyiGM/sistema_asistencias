from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep

from modules.core.repositories.departamento_repository import DepartamentoRepository
from modules.core.schemas.departamento_schema import (
    DepartamentoCreateSchema,
    DepartamentoListViewSchema,
    DepartamentoUpdateSchema,
    DepartamentoViewSchema,
)
from modules.core.services.departamento_service import DepartamentoService

departamento_route = APIRouter(prefix="/departamentos", tags=["departamentos"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_departamento_service(session: SessionDep) -> DepartamentoService:
    return DepartamentoService(session)


ServiceDep = Annotated[DepartamentoService, Depends(get_departamento_service)]


@departamento_route.get("/")
def obtener_todos_los_departamentos(
    service: ServiceDep,
    depend: AllRolesDep
) -> list[DepartamentoViewSchema]:
    return service.get_all_departamentos()


@departamento_route.get("/filtros")
def obtener_departamentos(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> DepartamentoListViewSchema:
    departamentos, page, total_page = service.get_all_filters_departamentos(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return DepartamentoListViewSchema(
        departamentos=departamentos,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@departamento_route.post("/")
def crear_departamento(
    departamento: DepartamentoCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> DepartamentoViewSchema:
    return service.create_departamento(departamento)


@departamento_route.get("/{departamento_id}")
def obtener_departamento_por_id(
    departamento_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> DepartamentoViewSchema:
    return service.get_departamento_by_id(departamento_id)


@departamento_route.put("/{departamento_id}")
def actualizar_departamento(
    departamento_id: UUID,
    departamento_actualizado: DepartamentoUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> DepartamentoViewSchema:
    return service.update_departamento(departamento_id, departamento_actualizado)


@departamento_route.patch("/{departamento_id}/status")
def activar_departamento(
    departamento_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> DepartamentoViewSchema:
    return service.change_departamento_status(departamento_id)
