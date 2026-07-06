from typing import Annotated

from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from databases.database import get_session
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep
from modules.core.schemas.ciudad_schema import (
    CiudadCreateSchema,
    CiudadListViewSchema,
    CiudadUpdateSchema,
    CiudadViewSchema,
)
from modules.core.services.ciudad_service import CiudadService


ciudad_route = APIRouter(prefix="/ciudades", tags=["ciudades"])


def get_ciudad_service(session: Session = Depends(get_session)) -> CiudadService:
    return CiudadService(session)


ServiceDep = Annotated[CiudadService, Depends(get_ciudad_service)]


@ciudad_route.get("/")
def obtener_todas_las_ciudades(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[CiudadViewSchema]:
    return service.get_all_ciudades()


@ciudad_route.get("/filtros")
def obtener_ciudades(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> CiudadListViewSchema:
    ciudades, page, total_page = service.get_all_filters_ciudades(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )

    return CiudadListViewSchema(
        ciudades=ciudades,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@ciudad_route.post("/")
def crear_ciudad(
    ciudad: CiudadCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> CiudadViewSchema:
    return service.create_ciudad(ciudad)


@ciudad_route.get("/{ciudad_id}")
def obtener_ciudad_por_id(
    ciudad_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> CiudadViewSchema:
    return service.get_ciudad_by_id(ciudad_id)


@ciudad_route.put("/{ciudad_id}")
def actualizar_ciudad(
    ciudad_id: UUID,
    ciudad_actualizada: CiudadUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> CiudadViewSchema:
    return service.update_ciudad(ciudad_id, ciudad_actualizada)


@ciudad_route.patch("/{ciudad_id}/status")
def cambiar_estado_ciudad(
    ciudad_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> CiudadViewSchema:
    return service.change_ciudad_status(ciudad_id)
