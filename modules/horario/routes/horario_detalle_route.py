from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminOrSuperDep
from databases.database import get_session
from modules.horario.schemas.horario_detalle_schema import (
    HorarioDetalleCreateSchema,
    HorarioDetalleListViewSchema,
    HorarioDetalleUpdateSchema,
    HorarioDetalleViewSchema,
)
from modules.horario.services.horario_detalle_service import HorarioDetalleService

horario_detalle_route = APIRouter(
    prefix="/horarios-detalles", tags=["horarios-detalles"]
)

SessionDep = Annotated[Session, Depends(get_session)]


def get_horario_detalle_service(session: SessionDep) -> HorarioDetalleService:
    return HorarioDetalleService(session)


ServiceDep = Annotated[HorarioDetalleService, Depends(get_horario_detalle_service)]


@horario_detalle_route.get("/")
def obtener_todos_los_detalles(
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> list[HorarioDetalleViewSchema]:
    return service.get_all_horarios_detalle()


@horario_detalle_route.get("/filtros")
def obtener_detalles(
    service: ServiceDep,
    depend: AdminOrSuperDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> HorarioDetalleListViewSchema:
    horario_detalles, page, total_page = service.get_all_filters_horarios_detalle(
        limit=limit,
        offset=offset,
        order_by=order_by,
    )
    return HorarioDetalleListViewSchema(
        horario_detalles=horario_detalles,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search="",
            page=page,
            total_page=total_page,
        ),
    )


@horario_detalle_route.post("/")
def crear_detalle(
    horario_detalle: HorarioDetalleCreateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> HorarioDetalleViewSchema:
    return service.create_horario_detalle(horario_detalle)


@horario_detalle_route.get("/{detalle_id}")
def obtener_detalle_por_id(
    detalle_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> HorarioDetalleViewSchema:
    return service.get_horario_detalle_by_id(detalle_id)


@horario_detalle_route.put("/{detalle_id}")
def actualizar_detalle(
    detalle_id: UUID,
    detalle_actualizado: HorarioDetalleUpdateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> HorarioDetalleViewSchema:
    return service.update_horario_detalle(detalle_id, detalle_actualizado)


@horario_detalle_route.patch("/{detalle_id}/status")
def cambiar_estado_detalle(
    detalle_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> HorarioDetalleViewSchema:
    return service.change_horario_detalle_status(detalle_id)
