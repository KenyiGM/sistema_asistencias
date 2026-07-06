from fastapi import Request
from fastapi.responses import JSONResponse

from modules.core.errors.departamento_error import (
    DepartamentoCodigoExisteException,
    DepartamentoNoEncontradoException,
)


def departamento_codigo_existe_handler(
    request: Request, exc: DepartamentoCodigoExisteException
):
    return JSONResponse(
        status_code=409,
        content={"message": "Departamento con el código proporcionado ya existe"},
    )


def departamento_no_existe_handler(
    request: Request, exc: DepartamentoNoEncontradoException
):
    return JSONResponse(
        status_code=404, content={"message": "Departamento no encontrado"}
    )
