from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep

from modules.core.repositories.estado_civil_repository import EstadoCivilRepository
from modules.core.schemas.estado_civil_schema import (
    EstadoCivilCreateSchema,
    EstadoCivilListViewSchema,
    EstadoCivilUpdateSchema,
    EstadoCivilViewSchema,
)
from modules.core.services.estado_civil_service import EstadoCivilService

estado_civil_route = APIRouter(prefix="/estados-civiles", tags=["estados-civiles"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_estado_civil_service(session: SessionDep) -> EstadoCivilService:
    return EstadoCivilService(session)


ServiceDep = Annotated[EstadoCivilService, Depends(get_estado_civil_service)]


@estado_civil_route.get("/")
def obtener_todos_los_estados_civiles(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[EstadoCivilViewSchema]:
    return service.get_all_estados_civiles()


@estado_civil_route.get("/filtros")
def obtener_estados_civiles(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> EstadoCivilListViewSchema:
    estados_civiles, page, total_page = service.get_all_filters_estados_civiles(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return EstadoCivilListViewSchema(
        estados_civiles=estados_civiles,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@estado_civil_route.post("/")
def crear_estado_civil(
    estado_civil: EstadoCivilCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> EstadoCivilViewSchema:
    return service.create_estado_civil(estado_civil)


@estado_civil_route.get("/{estado_civil_id}")
def obtener_estado_civil_por_id(
    estado_civil_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> EstadoCivilViewSchema:
    return service.get_estado_civil_by_id(estado_civil_id)


@estado_civil_route.put("/{estado_civil_id}")
def actualizar_estado_civil(
    estado_civil_id: UUID,
    estado_civil_actualizado: EstadoCivilUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> EstadoCivilViewSchema:
    return service.update_estado_civil(estado_civil_id, estado_civil_actualizado)


@estado_civil_route.patch("/{estado_civil_id}/status")
def cambiar_estado_civil(
    estado_civil_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> EstadoCivilViewSchema:
    return service.change_estado_civil_status(estado_civil_id)
