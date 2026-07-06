from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AdminOrSuperDep


from modules.core.repositories.colaborador_repository import ColaboradorRepository
from modules.core.schemas.colaborador_schema import (
    ColaboradorCreateSchema,
    ColaboradorListViewSchema,
    ColaboradorUpdateSchema,
    ColaboradorViewSchema,
)
from modules.core.services.colaborador_service import ColaboradorService

colaborador_route = APIRouter(prefix="/colaboradores", tags=["colaboradores"])


SessionDep = Annotated[Session, Depends(get_session)]


def get_colaborador_service(session: SessionDep) -> ColaboradorService:
    return ColaboradorService(session)


ServiceDep = Annotated[ColaboradorService, Depends(get_colaborador_service)]


@colaborador_route.get("/")
def obtener_todos_los_colaboradores(
    service: ServiceDep,
    depend: AdminOrSuperDep
) -> list[ColaboradorViewSchema]:
    return service.get_all_colaboradores()


@colaborador_route.get("/filtros")
def obtener_colaboradores(
    service: ServiceDep,
    depend: AdminOrSuperDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> ColaboradorListViewSchema:
    colaboradores, page, total_page = service.get_all_filters_colaboradores(
        offset=offset,
        order_by=order_by,
        limit=limit,
        search=search,
    )
    return ColaboradorListViewSchema(
        colaboradores=colaboradores,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@colaborador_route.post("/")
def crear_colaborador(
    colaborador: ColaboradorCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> ColaboradorViewSchema:
    return service.create_colaborador(colaborador)


@colaborador_route.get("/{colaborador_id}")
def obtener_colaborador_por_id(
    colaborador_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> ColaboradorViewSchema:
    return service.get_colaborador_by_id(colaborador_id)


@colaborador_route.put("/{colaborador_id}")
def actualizar_colaborador(
    colaborador_id: UUID,
    colaborador_actualizado: ColaboradorUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> ColaboradorViewSchema:
    return service.update_colaborador(colaborador_id, colaborador_actualizado)


@colaborador_route.patch("/{colaborador_id}/status")
def activar_colaborador(
    colaborador_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> ColaboradorViewSchema:
    return service.change_colaborador_status(colaborador_id)
