from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AdminOrSuperDep

from modules.core.repositories.ubicacion_repository import UbicacionRepository
from modules.core.schemas.ubicacion_schema import (
    UbicacionCreateSchema,
    UbicacionListViewSchema,
    UbicacionUpdateSchema,
    UbicacionViewSchema,
)
from modules.core.services.ubicacion_service import UbicacionService

ubicacion_route = APIRouter(prefix="/ubicaciones", tags=["ubicaciones"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_ubicacion_service(session: SessionDep) -> UbicacionService:
    return UbicacionService(session)


ServiceDep = Annotated[UbicacionService, Depends(get_ubicacion_service)]


@ubicacion_route.get("/")
def obtener_todas_las_ubicaciones(
    service: ServiceDep,
    depend: AdminOrSuperDep
) -> list[UbicacionViewSchema]:
    return service.get_all_ubicaciones()


@ubicacion_route.get("/filtros")
def obtener_ubicaciones(
    service: ServiceDep,
    depend: AdminOrSuperDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> UbicacionListViewSchema:
    ubicaciones, page, total_page = service.get_all_filters_ubicaciones(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return UbicacionListViewSchema(
        ubicaciones=ubicaciones,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@ubicacion_route.post("/")
def crear_ubicacion(
    ubicacion: UbicacionCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> UbicacionViewSchema:
    return service.create_ubicacion(ubicacion)


@ubicacion_route.get("/{ubicacion_id}")
def obtener_ubicacion_por_id(
    ubicacion_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> UbicacionViewSchema:
    return service.get_ubicacion_by_id(ubicacion_id)


@ubicacion_route.put("/{ubicacion_id}")
def actualizar_ubicacion(
    ubicacion_id: UUID,
    ubicacion_actualizada: UbicacionUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> UbicacionViewSchema:
    return service.update_ubicacion(ubicacion_id, ubicacion_actualizada)


@ubicacion_route.patch("/{ubicacion_id}/status")
def cambiar_ubicacion(
    ubicacion_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> UbicacionViewSchema:
    return service.change_ubicacion_status(ubicacion_id)
