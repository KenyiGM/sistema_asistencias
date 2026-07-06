from fastapi import APIRouter, FastAPI

routes = APIRouter()

from modules.core.sub_module import core_route
from modules.seguridad.sub_module import seguridad_route
from modules.organizacion.sub_module import organizacion_route
from modules.asistencia.sub_module import asistencias_route
from modules.horario.sub_module import horario_route

routes.include_router(core_route)
routes.include_router(seguridad_route)
routes.include_router(organizacion_route)
routes.include_router(asistencias_route)
routes.include_router(horario_route)


def register_exceptions_handlers(app: FastAPI):
    from modules.core.sub_handler import core_exceptions_handlers
    from modules.organizacion.sub_handler import organizacion_exceptions_handlers
    from modules.seguridad.sub_handler import seguridad_exceptions_handlers
    from modules.asistencia.sub_handler import asistencia_exceptions_handlers
    from modules.horario.sub_handler import horario_exceptions_handlers

    organizacion_exceptions_handlers(app)
    core_exceptions_handlers(app)
    seguridad_exceptions_handlers(app)
    asistencia_exceptions_handlers(app)
    horario_exceptions_handlers(app)


def generate_seeds():
    from modules.seguridad.sub_seed import seguridad_generar_seeds
    from modules.asistencia.sub_seed import asistencia_generar_seeds
    from modules.core.sub_seed import core_generar_seeds
    from modules.core.seeds.generar_datos_prueba import generar_datos_prueba

    core_generar_seeds()
    seguridad_generar_seeds()
    asistencia_generar_seeds()
    generar_datos_prueba()
