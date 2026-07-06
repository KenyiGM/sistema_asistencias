from fastapi import Request
from fastapi.responses import JSONResponse

from modules.organizacion.errors.empresa_error import EmpresaNoEncontradaException


def empresa_no_encontrada_handler(request: Request, exc: EmpresaNoEncontradaException):
    return JSONResponse(status_code=404, content={"message": "Empresa no encontrada"})
