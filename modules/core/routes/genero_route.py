from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep


from modules.core.repositories.genero_repository import GeneroRepository
from modules.core.schemas.genero_schema import (
    GeneroCreateSchema,
    GeneroListViewSchema,
    GeneroUpdateSchema,
    GeneroViewSchema,
)
from modules.core.services.genero_service import GeneroService

genero_route = APIRouter(prefix="/generos", tags=["generos"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_genero_service(session: SessionDep) -> GeneroService:
    return GeneroService(session)


ServiceDep = Annotated[GeneroService, Depends(get_genero_service)]


@genero_route.get("/")
def obtener_todos_los_generos(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[GeneroViewSchema]:
    return service.get_all_generos()


@genero_route.get("/filtros")
def obtener_generos(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> GeneroListViewSchema:
    generos, page, total_page = service.get_all_filters_generos(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return GeneroListViewSchema(
        generos=generos,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@genero_route.post("/")
def crear_genero(
    genero: GeneroCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> GeneroViewSchema:
    return service.create_genero(genero)


@genero_route.get("/{genero_id}")
def obtener_genero_por_id(
    genero_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> GeneroViewSchema:
    return service.get_genero_by_id(genero_id)


@genero_route.put("/{genero_id}")
def actualizar_genero(
    genero_id: UUID,
    genero_actualizado: GeneroUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> GeneroViewSchema:
    return service.update_genero(genero_id, genero_actualizado)


@genero_route.patch("/{genero_id}/status")
def cambiar_genero(
    genero_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> GeneroViewSchema:
    return service.change_genero_status(genero_id)
