from .handlers import area_handler, cargo_handler, empresa_handler, sede_handler
from .errors import area_error, cargo_error, empresa_error, sede_error

from fastapi import FastAPI


def organizacion_exceptions_handlers(app: FastAPI):
    # area
    app.add_exception_handler(
        area_error.AreaNoEncontradaException, area_handler.area_no_encontrada_handler
    )
    # cargo
    app.add_exception_handler(
        cargo_error.CargoNoEncontradoException,
        cargo_handler.cargo_no_encontrado_handler,
    )
    # empresa
    app.add_exception_handler(
        empresa_error.EmpresaNoEncontradaException,
        empresa_handler.empresa_no_encontrada_handler,
    )
    # sede
    app.add_exception_handler(
        sede_error.SedeNoEncontradaException, sede_handler.sede_no_encontrada_handler
    )
