from fastapi import APIRouter

core_route = APIRouter()

from modules.core.routes.colaborador_route import colaborador_route
from modules.core.routes.ciudad_route import ciudad_route
from modules.core.routes.departamento_route import departamento_route
from modules.core.routes.estado_civil_route import estado_civil_route
from modules.core.routes.genero_route import genero_route
from modules.core.routes.pais_route import pais_route
from modules.core.routes.ubicacion_route import ubicacion_route

core_route.include_router(colaborador_route)
core_route.include_router(ciudad_route)
core_route.include_router(departamento_route)
core_route.include_router(estado_civil_route)
core_route.include_router(genero_route)
core_route.include_router(pais_route)
core_route.include_router(ubicacion_route)
