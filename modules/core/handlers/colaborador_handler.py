from fastapi import Request
from fastapi.responses import JSONResponse

from modules.core.errors.colaborador_error import (
    ColaboradorCodigoExisteException,
    ColaboradorDniExisteException,
    ColaboradorCorreoExisteException,
    ColaboradorNoEncontradoException,
)


def colaborador_no_existe_handler(
    request: Request, exc: ColaboradorNoEncontradoException
):
    return JSONResponse(
        status_code=404, content={"message": "Colaborador no encontrado"}
    )


def colaborador_correo_existe_handler(
    request: Request, exc: ColaboradorCorreoExisteException
):
    return JSONResponse(
        status_code=409,
        content={"message": "Colaborador con el correo proporcionado ya existe"},
    )


def colaborador_dni_existe_handler(
    request: Request, exc: ColaboradorDniExisteException
):
    return JSONResponse(
        status_code=409,
        content={"message": "Colaborador con el DNI proporcionado ya existe"},
    )


def colaborador_codigo_existe_handler(
    request: Request, exc: ColaboradorCodigoExisteException
):
    return JSONResponse(
        status_code=409,
        content={"message": "Colaborador con el código proporcionado ya existe"},
    )
