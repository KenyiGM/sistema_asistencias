from modules.seguridad.models.usuario import Usuario
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by

from core.depends.rol_depend import get_current_user
from core.depends.roles_permitidos import AdminOrSuperDep, AllRolesDep

from modules.asistencia.schemas.asistencia_schema import (
    AsistenciaCreateSchema,
    AsistenciaListViewSchema,
    AsistenciaUpdateSchema,
    AsistenciaViewSchema,
)
from modules.asistencia.services.asistencia_service import AsistenciaService

asistencia_route = APIRouter(prefix="/asistencias", tags=["asistencias"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_asistencia_service(session: SessionDep) -> AsistenciaService:
    return AsistenciaService(session)


ServiceDep = Annotated[AsistenciaService, Depends(get_asistencia_service)]


@asistencia_route.get("/")
def obtener_todos_las_asistencias(
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> list[AsistenciaViewSchema]:
    return service.get_all_asistencias()


@asistencia_route.get("/filtros")
def obtener_asistencias(
    service: ServiceDep,
    depend: AdminOrSuperDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> AsistenciaListViewSchema:
    asistencias, page, total_page = service.get_all_filters_asistencias(
        offset=offset, order_by=order_by, limit=limit
    )
    return AsistenciaListViewSchema(
        asistencias=asistencias,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            page=page,
            total_page=total_page,
        ),
    )


@asistencia_route.post("/hoy")
def generar_asistencia_hoy(
    service: ServiceDep, depend: AllRolesDep, usuario: Annotated[Usuario, Depends(get_current_user)]
) -> AsistenciaViewSchema:
    return service.generar_asistencia_hoy(usuario)


@asistencia_route.post("/marcar/asistencia")
def marcar_asistencia(
    asistencia: AsistenciaCreateSchema, service: ServiceDep, depend: AllRolesDep
) -> AsistenciaViewSchema:
    return service.marcar_asistencia(asistencia)


@asistencia_route.post("/marcar/falta")
def marcar_falta(
    asistencia: AsistenciaCreateSchema, service: ServiceDep, depend: AdminOrSuperDep
) -> AsistenciaViewSchema:
    return service.marcar_falta(asistencia)


@asistencia_route.get("/{asistencia_id}")
def obtener_asistencia_por_id(
    asistencia_id: UUID, service: ServiceDep, depend: AdminOrSuperDep
) -> AsistenciaViewSchema:
    return service.get_asistencia_by_id(asistencia_id)


@asistencia_route.put("/{asistencia_id}")
def actualizar_asistencia(
    asistencia_id: UUID,
    asistencia_actualizada: AsistenciaUpdateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> AsistenciaViewSchema:
    return service.update_asistencia(asistencia_id, asistencia_actualizada)


@asistencia_route.patch("/{asistencia_id}/status")
def activar_asistencia(
    asistencia_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> AsistenciaViewSchema:
    return service.change_asistencia_status(asistencia_id)
