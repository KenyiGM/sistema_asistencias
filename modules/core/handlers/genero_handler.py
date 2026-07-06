from fastapi import Request
from fastapi.responses import JSONResponse

from modules.core.errors.genero_error import (
    GeneroNoEncontradoError,
    GeneroCodigoExisteError,
)


def genero_no_encontrado_handler(request: Request, exc: GeneroNoEncontradoError):
    return JSONResponse(status_code=404, content={"message": "Género no encontrado"})


def genero_codigo_existe_handler(request: Request, exc: GeneroCodigoExisteError):
    return JSONResponse(
        status_code=409,
        content={"message": "Género con el código proporcionado ya existe"},
    )
