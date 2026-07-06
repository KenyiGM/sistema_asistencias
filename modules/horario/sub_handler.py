from .handlers import (
    horario_handler,
    horario_detalle_handler,
    asignacion_handler,
)
from .errors import (
    horario_error,
    horario_detalle_error,
    asignacion_error,
)

from fastapi import FastAPI


def horario_exceptions_handlers(app: FastAPI):
    # horario
    app.add_exception_handler(
        horario_error.HorarioNoEncontradoException,
        horario_handler.horario_no_encontrado_handler,
    )
    app.add_exception_handler(
        horario_error.HorarioExisteException,
        horario_handler.horario_existe_handler,
    )
    # horario_detalle
    app.add_exception_handler(
        horario_detalle_error.HorarioDetalleNoEncontradoException,
        horario_detalle_handler.horario_detalle_no_encontrado_handler,
    )
    # asignacion
    app.add_exception_handler(
        asignacion_error.AsignacionNoEncontradoException,
        asignacion_handler.asignacion_no_encontrado_handler,
    )
    app.add_exception_handler(
        asignacion_error.AsignacionFechaInvalidaException,
        asignacion_handler.asignacion_fecha_invalida_handler,
    )
