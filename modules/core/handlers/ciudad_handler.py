from fastapi import Request
from fastapi.responses import JSONResponse

from modules.core.errors.ciudad_error import (
    CiudadNoEncontradaException,
    CodigoPostalExisteException,
)


def ciudad_no_existe_handler(request: Request, exc: CiudadNoEncontradaException):
    return JSONResponse(status_code=404, content={"message": "Ciudad no encontrada"})


def codigo_postal_existe_handler(request: Request, exc: CodigoPostalExisteException):
    return JSONResponse(
        status_code=409,
        content={"message": "Ciudad con el código postal proporcionado ya existe"},
    )
