from fastapi import Request
from fastapi.responses import JSONResponse

from modules.horario.errors.asignacion_error import (
    AsignacionNoEncontradoException,
    AsignacionFechaInvalidaException,
)


def asignacion_no_encontrado_handler(
    request: Request,
    exc: AsignacionNoEncontradoException,
):
    return JSONResponse(
        status_code=404,
        content={"message": "Asignación no encontrada"},
    )


def asignacion_fecha_invalida_handler(
    request: Request,
    exc: AsignacionFechaInvalidaException,
):
    return JSONResponse(
        status_code=400,
        content={"message": "Las fechas de asignación son inválidas"},
    )
