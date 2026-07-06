from fastapi import Request
from fastapi.responses import JSONResponse

from modules.organizacion.errors.cargo_error import CargoNoEncontradoException


def cargo_no_encontrado_handler(request: Request, exc: CargoNoEncontradoException):
    return JSONResponse(status_code=404, content={"message": "Cargo no encontrado"})
