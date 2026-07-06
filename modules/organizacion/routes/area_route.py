from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep
from databases.database import get_session

from modules.organizacion.repositories.area_repository import AreaRepository
from modules.organizacion.schemas.area_schema import (
    AreaCreateSchema,
    AreaListViewSchema,
    AreaUpdateSchema,
    AreaViewSchema,
)
from modules.organizacion.services.area_service import AreaService

area_route = APIRouter(prefix="/areas", tags=["areas"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_area_service(session: SessionDep) -> AreaService:
    return AreaService(AreaRepository(session))


ServiceDep = Annotated[AreaService, Depends(get_area_service)]


@area_route.get("/")
def obtener_todas_las_areas(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[AreaViewSchema]:
    return service.get_all_areas()


@area_route.get("/filtros")
def obtener_areas(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> AreaListViewSchema:
    areas, page, total_page = service.get_all_filters_areas(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return AreaListViewSchema(
        areas=areas,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@area_route.post("/")
def crear_area(
    area: AreaCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> AreaViewSchema:
    return service.create_area(area)


@area_route.get("/{area_id}")
def obtener_area_por_id(
    area_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> AreaViewSchema:
    return service.get_area_by_id(area_id)


@area_route.put("/{area_id}")
def actualizar_area(
    area_id: UUID,
    area_actualizada: AreaUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> AreaViewSchema:
    return service.update_area(area_id, area_actualizada)


@area_route.patch("/{area_id}/status")
def cambiar_estado_area(
    area_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> AreaViewSchema:
    return service.change_area_status(area_id)
