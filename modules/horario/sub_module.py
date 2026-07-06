from fastapi import APIRouter

horario_route = APIRouter()

from modules.horario.routes.horario_route import horario_route as hr_route
from modules.horario.routes.horario_detalle_route import horario_detalle_route
from modules.horario.routes.asignacion_route import asignacion_route

horario_route.include_router(hr_route)
horario_route.include_router(horario_detalle_route)
horario_route.include_router(asignacion_route)
