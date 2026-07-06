from modules.asistencia.errors.asistencia_error import AsistenciaNoAsignadaException
from fastapi import Request
from fastapi.responses import JSONResponse

from modules.asistencia.errors.asistencia_error import (
    AsistenciaNoGeneradoException,
    AsistenciaSinHorarioHoyException,
    AsistenciaMarcadaException,
    AsistenciaYaGeneradaException,
    AsistenciaFaltaException
)


def asistencia_no_generado_handler(
    request: Request, exc: AsistenciaNoGeneradoException
):
    return JSONResponse(
        status_code=404, content={"message": "Asistencia no encontrada"}
    )


def asistencia_sin_horario_hoy_handler(
    request: Request, exc: AsistenciaSinHorarioHoyException
):
    return JSONResponse(
        status_code=400,
        content={
            "message": "Marcacion de salida inválida, no se ha encontrado marcacion de entrada"
        },
    )


def asistencia_marcada_handler(request: Request, exc: AsistenciaMarcadaException):
    return JSONResponse(
        status_code=400,
        content={"message": "La asistencia ya ha sido marcada"},
    )


def asistencia_ya_generada_handler(
    request: Request, exc: AsistenciaYaGeneradaException
):
    return JSONResponse(
        status_code=400,
        content={"message": "La asistencia ya ha sido generada"},
    )


def asistencia_no_asignada_handler(
    request: Request, exc: AsistenciaNoAsignadaException
):
    return JSONResponse(
        status_code=400,
        content={"message": "No se ha asignado horario al colaborador"},
    )


def asistencia_falta_handler(request: Request, exc: AsistenciaFaltaException):
    return JSONResponse(
        status_code=400,
        content={"message": "No se puede marcar la asistencia porque esta marcada como falta"},
    )
