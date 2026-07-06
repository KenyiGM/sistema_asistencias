from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep
from databases.database import get_session
from modules.organizacion.repositories.empresa_repository import EmpresaRepository
from modules.organizacion.schemas.empresa_schema import (
    EmpresaCreateSchema,
    EmpresaListViewSchema,
    EmpresaUpdateSchema,
    EmpresaViewSchema,
)
from modules.organizacion.services.empresa_service import EmpresaService

empresa_route = APIRouter(prefix="/empresas", tags=["empresas"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_empresa_service(session: SessionDep) -> EmpresaService:
    return EmpresaService(EmpresaRepository(session))


ServiceDep = Annotated[EmpresaService, Depends(get_empresa_service)]


@empresa_route.get("/")
def obtener_todas_las_empresas(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[EmpresaViewSchema]:
    return service.get_all_empresas()


@empresa_route.get("/filtros")
def obtener_empresas(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> EmpresaListViewSchema:
    empresas, page, total_page = service.get_all_filters_empresas(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return EmpresaListViewSchema(
        empresas=empresas,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@empresa_route.post("/")
def crear_empresa(
    empresa: EmpresaCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> EmpresaViewSchema:
    return service.create_empresa(empresa)


@empresa_route.get("/{empresa_id}")
def obtener_empresa_por_id(
    empresa_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> EmpresaViewSchema:
    return service.get_empresa_by_id(empresa_id)


@empresa_route.put("/{empresa_id}")
def actualizar_empresa(
    empresa_id: UUID,
    empresa_actualizada: EmpresaUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> EmpresaViewSchema:
    return service.update_empresa(empresa_id, empresa_actualizada)


@empresa_route.patch("/{empresa_id}/status")
def cambiar_estado_empresa(
    empresa_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> EmpresaViewSchema:
    return service.change_empresa_status(empresa_id)
