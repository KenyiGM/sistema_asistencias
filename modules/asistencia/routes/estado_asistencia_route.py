from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep

from modules.asistencia.schemas.estado_asistencia_schema import (
    EstadoAsistenciaCreateSchema,
    EstadoAsistenciaListViewSchema,
    EstadoAsistenciaUpdateSchema,
    EstadoAsistenciaViewSchema,
)
from modules.asistencia.services.estado_asistencia_service import (
    EstadoAsistenciaService,
)

estado_asistencia_route = APIRouter(
    prefix="/estado-asistencias", tags=["estado_asistencias"]
)

SessionDep = Annotated[Session, Depends(get_session)]


def get_estado_asistencia_service(session: SessionDep) -> EstadoAsistenciaService:
    return EstadoAsistenciaService(session)


ServiceDep = Annotated[EstadoAsistenciaService, Depends(get_estado_asistencia_service)]


@estado_asistencia_route.get("/")
def obtener_todos_los_estado_asistencias(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[EstadoAsistenciaViewSchema]:
    return service.get_all_estado_asistencias()


@estado_asistencia_route.get("/filtros")
def obtener_estado_asistencias(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> EstadoAsistenciaListViewSchema:
    estado_asistencias, page, total_page = service.get_all_filters_estado_asistencias(
        offset=offset,
        order_by=order_by,
        limit=limit,
        search=search,
    )
    return EstadoAsistenciaListViewSchema(
        estado_asistencias=estado_asistencias,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@estado_asistencia_route.post("/")
def crear_estado_asistencia(
    estado_asistencia: EstadoAsistenciaCreateSchema, service: ServiceDep, depend: AdminDep
) -> EstadoAsistenciaViewSchema:
    return service.create_estado_asistencia(estado_asistencia)


@estado_asistencia_route.get("/{estado_asistencia_id}")
def obtener_estado_asistencia_por_id(
    estado_asistencia_id: UUID, service: ServiceDep, depend: AllRolesDep
) -> EstadoAsistenciaViewSchema:
    return service.get_estado_asistencia_by_id(estado_asistencia_id)


@estado_asistencia_route.put("/{estado_asistencia_id}")
def actualizar_estado_asistencia(
    estado_asistencia_id: UUID,
    estado_asistencia_actualizada: EstadoAsistenciaUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> EstadoAsistenciaViewSchema:
    return service.update_estado_asistencia(
        estado_asistencia_id, estado_asistencia_actualizada
    )


@estado_asistencia_route.patch("/{estado_asistencia_id}/status")
def activar_estado_asistencia(
    estado_asistencia_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> EstadoAsistenciaViewSchema:
    return service.change_estado_asistencia_status(estado_asistencia_id)
