from fastapi import APIRouter

seguridad_route = APIRouter()

from modules.seguridad.routes.rol_route import rol_route
from modules.seguridad.routes.usuario_route import usuario_route
from modules.seguridad.routes.autenticacion_route import auth_route

seguridad_route.include_router(rol_route)
seguridad_route.include_router(usuario_route)
seguridad_route.include_router(auth_route)
