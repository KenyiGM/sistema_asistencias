from fastapi import APIRouter

organizacion_route = APIRouter()

from modules.organizacion.routes.area_route import area_route
from modules.organizacion.routes.cargo_route import cargo_route
from modules.organizacion.routes.empresa_route import empresa_route
from modules.organizacion.routes.sede_route import sede_route

organizacion_route.include_router(area_route)
organizacion_route.include_router(cargo_route)
organizacion_route.include_router(empresa_route)
organizacion_route.include_router(sede_route)
