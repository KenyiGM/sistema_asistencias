from core.depends.roles_permitidos import AllRolesDep
from core.depends.rol_depend import get_current_user
from modules.seguridad.schemas.usuario_schema import UsuarioViewSchema
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from databases.database import get_session
from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminOrSuperDep

from modules.asistencia.schemas.tardanza_schema import (
    TardanzaCreateSchema,
    TardanzaListViewSchema,
    TardanzaUpdateSchema,
    TardanzaViewSchema,
    JustificarTardanzaSchema,
)
from modules.asistencia.services.tardanza_service import TardanzaService

tardanza_route = APIRouter(prefix="/tardanzas", tags=["tardanzas"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_tardanza_service(session: SessionDep) -> TardanzaService:
    return TardanzaService(session)


ServiceDep = Annotated[TardanzaService, Depends(get_tardanza_service)]


@tardanza_route.get("/")
def obtener_todas_las_tardanzas(
    service: ServiceDep, depend: AdminOrSuperDep
) -> list[TardanzaViewSchema]:
    return service.get_all_tardanzas()


@tardanza_route.get("/filtros")
def obtener_tardanzas(
    service: ServiceDep,
    depend: AdminOrSuperDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> TardanzaListViewSchema:
    tardanzas, page, total_page = service.get_all_filters_tardanzas(
        offset=offset,
        order_by=order_by,
        limit=limit,
    )
    return TardanzaListViewSchema(
        tardanzas=tardanzas,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            page=page,
            total_page=total_page,
        ),
    )


@tardanza_route.post("/")
def crear_tardanza(
    tardanza: TardanzaCreateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> TardanzaViewSchema:
    return service.create_tardanza(tardanza)


@tardanza_route.post("/me")
def obtener_mi_tardanza(
    service: ServiceDep,
    depend: AllRolesDep,
    usuario: Annotated[UsuarioViewSchema, Depends(get_current_user)],
) -> TardanzaViewSchema:
    return service.get_my_tardanza(usuario)

@tardanza_route.get("/{tardanza_id}")
def obtener_tardanza_por_id(
    tardanza_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> TardanzaViewSchema:
    return service.get_tardanza_by_id(tardanza_id)


@tardanza_route.put("/{tardanza_id}")
def actualizar_tardanza(
    tardanza_id: UUID,
    tardanza_actualizada: TardanzaUpdateSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> TardanzaViewSchema:
    return service.update_tardanza(tardanza_id, tardanza_actualizada)


@tardanza_route.patch("/{tardanza_id}/status")
def activar_tardanza(
    tardanza_id: UUID,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> TardanzaViewSchema:
    return service.change_tardanza_status(tardanza_id)


@tardanza_route.patch("/{tardanza_id}/justificar")
def justificar_tardanza(
    tardanza_id: UUID,
    justificacion_data: JustificarTardanzaSchema,
    service: ServiceDep,
    depend: AdminOrSuperDep,
) -> TardanzaViewSchema:
    return service.justificar_tardanza(tardanza_id, justificacion_data.justificacion)
