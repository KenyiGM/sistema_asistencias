from fastapi import Request
from fastapi.responses import JSONResponse

from modules.core.errors.estado_civil_error import (
    EstadoCivilNoEncontradoError,
    EstadoCivilCodigoExisteError,
)


def estado_civil_no_encontrado_handler(
    request: Request, exc: EstadoCivilNoEncontradoError
):
    return JSONResponse(
        status_code=404, content={"message": "Estado civil no encontrado"}
    )


def estado_civil_codigo_existe_handler(
    request: Request, exc: EstadoCivilCodigoExisteError
):
    return JSONResponse(
        status_code=409,
        content={"message": "Estado civil con el código proporcionado ya existe"},
    )
