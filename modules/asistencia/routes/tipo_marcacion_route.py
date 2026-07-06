from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep

from modules.asistencia.schemas.tipo_marcacion_schema import (
    TipoMarcacionCreateSchema,
    TipoMarcacionListViewSchema,
    TipoMarcacionUpdateSchema,
    TipoMarcacionViewSchema,
)
from modules.asistencia.services.tipo_marcacion_service import TipoMarcacionService

tipo_marcacion_route = APIRouter(prefix="/tipo-marcaciones", tags=["tipo_marcaciones"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_tipo_marcacion_service(session: SessionDep) -> TipoMarcacionService:
    return TipoMarcacionService(session)


ServiceDep = Annotated[TipoMarcacionService, Depends(get_tipo_marcacion_service)]


@tipo_marcacion_route.get("/")
def obtener_todos_los_tipo_marcaciones(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[TipoMarcacionViewSchema]:
    return service.get_all_tipo_marcaciones()


@tipo_marcacion_route.get("/filtros")
def obtener_tipo_marcaciones(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> TipoMarcacionListViewSchema:
    tipo_marcaciones, page, total_page = service.get_all_filters_tipo_marcaciones(
        offset=offset,
        order_by=order_by,
        limit=limit,
        search=search,
    )
    return TipoMarcacionListViewSchema(
        tipo_marcaciones=tipo_marcaciones,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@tipo_marcacion_route.post("/")
def crear_tipo_marcacion(
    tipo_marcacion: TipoMarcacionCreateSchema, service: ServiceDep, depend: AdminDep
) -> TipoMarcacionViewSchema:
    return service.create_tipo_marcacion(tipo_marcacion)


@tipo_marcacion_route.get("/{tipo_marcacion_id}")
def obtener_tipo_marcacion_por_id(
    tipo_marcacion_id: UUID, service: ServiceDep, depend: AllRolesDep
) -> TipoMarcacionViewSchema:
    return service.get_tipo_marcacion_by_id(tipo_marcacion_id)


@tipo_marcacion_route.put("/{tipo_marcacion_id}")
def actualizar_tipo_marcacion(
    tipo_marcacion_id: UUID,
    tipo_marcacion_actualizada: TipoMarcacionUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> TipoMarcacionViewSchema:
    return service.update_tipo_marcacion(tipo_marcacion_id, tipo_marcacion_actualizada)


@tipo_marcacion_route.patch("/{tipo_marcacion_id}/status")
def activar_tipo_marcacion(
    tipo_marcacion_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> TipoMarcacionViewSchema:
    return service.change_tipo_marcacion_status(tipo_marcacion_id)
