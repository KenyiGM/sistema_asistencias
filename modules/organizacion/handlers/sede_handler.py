from fastapi import Request
from fastapi.responses import JSONResponse

from modules.organizacion.errors.sede_error import SedeNoEncontradaException


def sede_no_encontrada_handler(request: Request, exc: SedeNoEncontradaException):
    return JSONResponse(status_code=404, content={"message": "Sede no encontrada"})
