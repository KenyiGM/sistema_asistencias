from fastapi import Request
from fastapi.responses import JSONResponse

from modules.asistencia.errors.marcacion_error import (
    MarcacionConsecutivaInvalidaException,
    MarcacionInicioInvalidoException,
    MarcacionNoEncontradaException,
)


def marcacion_no_encontrado_handler(
    request: Request, exc: MarcacionNoEncontradaException
):
    return JSONResponse(status_code=404, content={"message": "Marcacion no encontrada"})


def marcacion_inicio_invalido_handler(
    request: Request, exc: MarcacionInicioInvalidoException
):
    return JSONResponse(
        status_code=400,
        content={
            "message": "Marcacion de salida inválida, no se ha encontrado marcacion de entrada"
        },
    )


def marcacion_consecutiva_invalida_handler(
    request: Request, exc: MarcacionConsecutivaInvalidaException
):
    return JSONResponse(
        status_code=400,
        content={
            "message": "No se puede marcar dos veces el mismo tipo de marcacion consecutivamente"
        },
    )
