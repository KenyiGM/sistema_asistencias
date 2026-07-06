from fastapi import Request
from fastapi.responses import JSONResponse

from modules.core.errors.pais_error import (
    PaisNoEncontradoError,
    PaisCodigoExistenteError,
)


def pais_no_encontrado_handler(request: Request, exc: PaisNoEncontradoError):
    return JSONResponse(status_code=404, content={"message": "País no encontrado"})


def pais_codigo_existe_handler(request: Request, exc: PaisCodigoExistenteError):
    return JSONResponse(
        status_code=409,
        content={"message": "País con el código proporcionado ya existe"},
    )
