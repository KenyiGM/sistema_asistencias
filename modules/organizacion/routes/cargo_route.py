from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from pydantic import AfterValidator
from sqlmodel import Session

from core.http.pagination_schema import PaginationBase
from core.utils.validacion import verificar_order_by
from core.depends.roles_permitidos import AdminDep, AllRolesDep
from databases.database import get_session
from modules.organizacion.repositories.cargo_repository import CargoRepository
from modules.organizacion.schemas.cargo_schema import (
    CargoCreateSchema,
    CargoListViewSchema,
    CargoUpdateSchema,
    CargoViewSchema,
)
from modules.organizacion.services.cargo_service import CargoService

cargo_route = APIRouter(prefix="/cargos", tags=["cargos"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_cargo_service(session: SessionDep) -> CargoService:
    return CargoService(CargoRepository(session))


ServiceDep = Annotated[CargoService, Depends(get_cargo_service)]


@cargo_route.get("/")
def obtener_todos_los_cargos(
    service: ServiceDep,
    depend: AllRolesDep,
) -> list[CargoViewSchema]:
    return service.get_all_cargos()


@cargo_route.get("/filtros")
def obtener_cargos(
    service: ServiceDep,
    depend: AllRolesDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    order_by: Annotated[str, AfterValidator(verificar_order_by)] = "creado_en",
    search: Annotated[str, Query()] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 100,
) -> CargoListViewSchema:
    cargos, page, total_page = service.get_all_filters_cargos(
        limit=limit,
        offset=offset,
        order_by=order_by,
        search=search,
    )
    return CargoListViewSchema(
        cargos=cargos,
        pagination=PaginationBase(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
            page=page,
            total_page=total_page,
        ),
    )


@cargo_route.post("/")
def crear_cargo(
    cargo: CargoCreateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> CargoViewSchema:
    return service.create_cargo(cargo)


@cargo_route.get("/{cargo_id}")
def obtener_cargo_por_id(
    cargo_id: UUID,
    service: ServiceDep,
    depend: AllRolesDep,
) -> CargoViewSchema:
    return service.get_cargo_by_id(cargo_id)


@cargo_route.put("/{cargo_id}")
def actualizar_cargo(
    cargo_id: UUID,
    cargo_actualizado: CargoUpdateSchema,
    service: ServiceDep,
    depend: AdminDep,
) -> CargoViewSchema:
    return service.update_cargo(cargo_id, cargo_actualizado)


@cargo_route.patch("/{cargo_id}/status")
def cambiar_estado_cargo(
    cargo_id: UUID,
    service: ServiceDep,
    depend: AdminDep,
) -> CargoViewSchema:
    return service.change_cargo_status(cargo_id)
