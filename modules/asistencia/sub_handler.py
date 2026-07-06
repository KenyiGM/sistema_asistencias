from .handlers import (
    marcacion_handler,
    tipo_marcacion_handler,
    tardanza_handler,
    asistencia_handler,
)
from .errors import (
    marcacion_error,
    tipo_marcacion_error,
    tardanza_error,
    asistencia_error,
)

from fastapi import FastAPI


def asistencia_exceptions_handlers(app: FastAPI):
    # marcacion
    app.add_exception_handler(
        marcacion_error.MarcacionNoEncontradaException,
        marcacion_handler.marcacion_no_encontrado_handler,
    )
    app.add_exception_handler(
        marcacion_error.MarcacionInicioInvalidoException,
        marcacion_handler.marcacion_inicio_invalido_handler,
    )
    app.add_exception_handler(
        marcacion_error.MarcacionConsecutivaInvalidaException,
        marcacion_handler.marcacion_consecutiva_invalida_handler,
    )
    # tipo_marcacion
    app.add_exception_handler(
        tipo_marcacion_error.TipoMarcacionNoEncontradaException,
        tipo_marcacion_handler.tipo_marcacion_no_encontrada_handler,
    )
    # tardanza
    app.add_exception_handler(
        tardanza_error.TardanzaNoEncontradaException,
        tardanza_handler.tardanza_no_encontrada_handler,
    )
    # asistencia
    app.add_exception_handler(
        asistencia_error.AsistenciaNoGeneradoException,
        asistencia_handler.asistencia_no_generado_handler,
    )
    app.add_exception_handler(
        asistencia_error.AsistenciaSinHorarioHoyException,
        asistencia_handler.asistencia_sin_horario_hoy_handler,
    )
    app.add_exception_handler(
        asistencia_error.AsistenciaMarcadaException,
        asistencia_handler.asistencia_marcada_handler,
    )
    app.add_exception_handler(
        asistencia_error.AsistenciaYaGeneradaException,
        asistencia_handler.asistencia_ya_generada_handler,
    )
    app.add_exception_handler(
        asistencia_error.AsistenciaNoAsignadaException,
        asistencia_handler.asistencia_no_asignada_handler,
    )
    app.add_exception_handler(
        asistencia_error.AsistenciaFaltaException,
        asistencia_handler.asistencia_falta_handler,
    )