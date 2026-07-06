from fastapi import Request
from fastapi.responses import JSONResponse

from modules.core.errors.ubicacion_error import UbicacionNoEncontradaException


def ubicacion_no_encontrada_handler(
    request: Request, exc: UbicacionNoEncontradaException
):
    return JSONResponse(status_code=404, content={"message": "Ubicación no encontrada"})
