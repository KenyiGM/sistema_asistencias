from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep
from databases.database import get_session
from modules.organizacion.repositories.sede_repository import SedeRepository
from modules.organizacion.schemas.sede_schema import (
    SedeCreateSchema,
    SedeListViewSchema,
    SedeUpdateSchema,
    SedeViewSchema,
)
from modules.organizacion.services.sede_service import SedeService

sede_route = APIRouter(prefix="/sedes", tags=["sedes"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_sede_service(session: SessionDep) -> SedeService:
    return SedeService(SedeRepository(session))


ServiceDep = Annotated[SedeService, Depends(get_sede_service)]


@sede_route.get("/")
def obtener_todas_las_sedes(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[SedeViewSchema]:
    return service.get_all_sedes()


@sede_route.get("/filtros")
def obtener_sedes(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> SedeListViewSchema:
    sedes, page, total_page = service.get_all_filters_sedes(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return SedeListViewSchema(
        sedes=sedes,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@sede_route.post("/")
def crear_sede(
    sede: SedeCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> SedeViewSchema:
    return service.create_sede(sede)


@sede_route.get("/{sede_id}")
def obtener_sede_por_id(
    sede_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> SedeViewSchema:
    return service.get_sede_by_id(sede_id)


@sede_route.put("/{sede_id}")
def actualizar_sede(
    sede_id: UUID,
    sede_actualizada: SedeUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> SedeViewSchema:
    return service.update_sede(sede_id, sede_actualizada)


@sede_route.patch("/{sede_id}/status")
def cambiar_estado_sede(
    sede_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> SedeViewSchema:
    return service.change_sede_status(sede_id)
