from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep


from modules.core.repositories.pais_repository import PaisRepository
from modules.core.schemas.pais_schema import (
    PaisCreateSchema,
    PaisListViewSchema,
    PaisUpdateSchema,
    PaisViewSchema,
)
from modules.core.services.pais_service import PaisService

pais_route = APIRouter(prefix="/paises", tags=["paises"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_pais_service(session: SessionDep) -> PaisService:
    return PaisService(session)


ServiceDep = Annotated[PaisService, Depends(get_pais_service)]


@pais_route.get("/")
def obtener_todos_los_paises(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[PaisViewSchema]:
    return service.get_all_paises()


@pais_route.get("/filtros")
def obtener_paises(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> PaisListViewSchema:
    paises, page, total_page = service.get_all_filters_paises(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return PaisListViewSchema(
        paises=paises,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@pais_route.post("/")
def crear_pais(
    pais: PaisCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> PaisViewSchema:
    return service.create_pais(pais)


@pais_route.get("/{pais_id}")
def obtener_pais_por_id(
    pais_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> PaisViewSchema:
    return service.get_pais_by_id(pais_id)


@pais_route.put("/{pais_id}")
def actualizar_pais(
    pais_id: UUID,
    pais_actualizado: PaisUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> PaisViewSchema:
    return service.update_pais(pais_id, pais_actualizado)


@pais_route.patch("/{pais_id}/status")
def cambiar_pais(
    pais_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> PaisViewSchema:
    return service.change_pais_status(pais_id)
