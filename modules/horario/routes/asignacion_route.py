from modules.seguridad.schemas.usuario_schema import UsuarioViewSchema
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from databases.database import get_session
from core.depends.rol_depend import get_current_user
from core.depends.roles_permitidos import AdminOrSuperDep, AllRolesDep


from modules.horario.schemas.asignacion_schema import (
    AsignacionCreateSchema,
    AsignacionListViewSchema,
    AsignacionUpdateSchema,
    AsignacionViewSchema,
)
from modules.horario.services.asignacion_service import AsignacionService

asignacion_route = APIRouter(prefix="/asignaciones", tags=["asignaciones"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_asignacion_service(session: SessionDep) -> AsignacionService:
    return AsignacionService(session)


ServiceDep = Annotated[AsignacionService, Depends(get_asignacion_service)]


@asignacion_route.get("/")
def obtener_todas_las_asignaciones(
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> list[AsignacionViewSchema]:
    return service.get_all_asignaciones()


@asignacion_route.get("/filtros")
def obtener_asignaciones(
    service: ServiceDep,
    depend: AdminOrSuperDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> AsignacionListViewSchema:
    asignaciones, page, total_page = service.get_all_filters_asignaciones(
        limit=limit,
        offset=offset,
        order_by=order_by,
    )
    return AsignacionListViewSchema(
        asignaciones=asignaciones,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            page=page,
            total_page=total_page,
        ),
    )


@asignacion_route.post("/")
def crear_asignacion(
    asignacion: AsignacionCreateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> AsignacionViewSchema:
    return service.create_asignacion(asignacion)


@asignacion_route.get("/me")
def obtener_mi_asignacion(
    service: ServiceDep,
    depend: AllRolesDep,
    usuario: Annotated[UsuarioViewSchema, Depends(get_current_user)],
) -> AsignacionViewSchema:
    return service.get_my_asignacion(usuario)


@asignacion_route.get("/{colaborador_id}")
def obtener_asignacion_por_colaborador_id(
    colaborador_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> AsignacionViewSchema:
    return service.get_asignacion_by_colaborador_id(colaborador_id)


@asignacion_route.get("/{asignacion_id}")
def obtener_asignacion_por_id(
    asignacion_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> AsignacionViewSchema:
    return service.get_asignacion_by_id(asignacion_id)


@asignacion_route.put("/{asignacion_id}")
def actualizar_asignacion(
    asignacion_id: UUID,
    asignacion_actualizada: AsignacionUpdateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> AsignacionViewSchema:
    return service.update_asignacion(asignacion_id, asignacion_actualizada)


@asignacion_route.patch("/{asignacion_id}/status")
def cambiar_estado_asignacion(
    asignacion_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> AsignacionViewSchema:
    return service.change_asignacion_status(asignacion_id)
