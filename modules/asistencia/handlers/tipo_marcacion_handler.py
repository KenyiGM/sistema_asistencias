from fastapi import Request
from fastapi.responses import JSONResponse

from modules.asistencia.errors.tipo_marcacion_error import (
    TipoMarcacionNoEncontradaException,
)


def tipo_marcacion_no_encontrada_handler(
    request: Request, exc: TipoMarcacionNoEncontradaException
):
    return JSONResponse(
        status_code=404, content={"message": "Tipo de marcación no encontrada"}
    )
