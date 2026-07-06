from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminOrSuperDep
from databases.database import get_session

from modules.horario.schemas.horario_schema import (
    HorarioCreateSchema,
    HorarioListViewSchema,
    HorarioUpdateSchema,
    HorarioViewSchema,
)
from modules.horario.services.horario_service import HorarioService

horario_route = APIRouter(prefix="/horarios", tags=["horarios"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_horario_service(session: SessionDep) -> HorarioService:
    return HorarioService(session)


ServiceDep = Annotated[HorarioService, Depends(get_horario_service)]


@horario_route.get("/")
def obtener_todos_los_horarios(
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> list[HorarioViewSchema]:
    return service.get_all_horarios()


@horario_route.get("/filtros")
def obtener_horarios(
    service: ServiceDep,
    depend: AdminOrSuperDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> HorarioListViewSchema:
    horarios, page, total_page = service.get_all_filters_horarios(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return HorarioListViewSchema(
        horarios=horarios,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@horario_route.post("/")
def crear_horario(
    horario: HorarioCreateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> HorarioViewSchema:
    return service.create_horario(horario)


@horario_route.get("/{horario_id}")
def obtener_horario_por_id(
    horario_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> HorarioViewSchema:
    return service.get_horario_by_id(horario_id)


@horario_route.put("/{horario_id}")
def actualizar_horario(
    horario_id: UUID,
    horario_actualizado: HorarioUpdateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> HorarioViewSchema:
    return service.update_horario(horario_id, horario_actualizado)


@horario_route.patch("/{horario_id}/status")
def cambiar_estado_horario(
    horario_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> HorarioViewSchema:
    return service.change_horario_status(horario_id)
