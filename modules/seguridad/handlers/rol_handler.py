from fastapi import Request
from fastapi.responses import JSONResponse

from modules.seguridad.errors.rol_error import (
    RolNoEncontradoException,
    RolCodigoExistenteException,
)


def rol_no_encontrado_handler(request: Request, exc: RolNoEncontradoException):
    return JSONResponse(status_code=404, content={"message": "Rol no encontrado"})


def rol_existe_handler(request: Request, exc: RolCodigoExistenteException):
    return JSONResponse(
        status_code=409,
        content={"message": "Rol con el código proporcionado ya existe"},
    )
