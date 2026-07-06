from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminOrSuperDep

from modules.asistencia.schemas.marcacion_schema import (
    MarcacionCreateSchema,
    MarcacionListViewSchema,
    MarcacionUpdateSchema,
    MarcacionViewSchema,
)
from modules.asistencia.services.marcacion_service import MarcacionService

marcacion_route = APIRouter(prefix="/marcaciones", tags=["marcaciones"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_marcacion_service(session: SessionDep) -> MarcacionService:
    return MarcacionService(session)


ServiceDep = Annotated[MarcacionService, Depends(get_marcacion_service)]


@marcacion_route.get("/")
def obtener_todas_las_marcaciones(service: ServiceDep, depend: AdminOrSuperDep) -> list[MarcacionViewSchema]:
    return service.get_all_marcaciones()


@marcacion_route.get("/filtros")
def obtener_marcaciones(
    service: ServiceDep,
    depend: AdminOrSuperDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> MarcacionListViewSchema:
    marcaciones, page, total_page = service.get_all_filters_marcaciones(
        offset=offset,
        order_by=order_by,
        limit=limit,
        search=search,
    )
    return MarcacionListViewSchema(
        marcaciones=marcaciones,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@marcacion_route.post("/")
def crear_marcacion(
    marcacion: MarcacionCreateSchema, service: ServiceDep
) -> MarcacionViewSchema:
    return service.create_marcacion(marcacion)


@marcacion_route.get("/{marcacion_id}")
def obtener_marcacion_por_id(
    marcacion_id: UUID, service: ServiceDep
) -> MarcacionViewSchema:
    return service.get_marcacion_by_id(marcacion_id)


@marcacion_route.put("/{marcacion_id}")
def actualizar_marcacion(
    marcacion_id: UUID,
    marcacion_actualizada: MarcacionUpdateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> MarcacionViewSchema:
    return service.update_marcacion(marcacion_id, marcacion_actualizada)


@marcacion_route.patch("/{marcacion_id}/status")
def activar_marcacion(
    marcacion_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> MarcacionViewSchema:
    return service.change_marcacion_status(marcacion_id)
