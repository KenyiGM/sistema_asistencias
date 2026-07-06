from fastapi import Request
from fastapi.responses import JSONResponse

from modules.organizacion.errors.area_error import AreaNoEncontradaException


def area_no_encontrada_handler(request: Request, exc: AreaNoEncontradaException):
    return JSONResponse(status_code=404, content={"message": "Área no encontrada"})
