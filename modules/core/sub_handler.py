from .handlers import (
    ciudad_handler,
    colaborador_handler,
    departamento_handler,
    estado_civil_handler,
    genero_handler,
    pais_handler,
    ubicacion_handler,
)
from modules.core.errors import (
    ciudad_error,
    colaborador_error,
    departamento_error,
    estado_civil_error,
    genero_error,
    pais_error,
    ubicacion_error,
)

from fastapi import FastAPI


def core_exceptions_handlers(app: FastAPI):
    # ciudad
    app.add_exception_handler(
        ciudad_error.CiudadNoEncontradaException,
        ciudad_handler.ciudad_no_existe_handler,
    )
    app.add_exception_handler(
        ciudad_error.CodigoPostalExisteException,
        ciudad_handler.codigo_postal_existe_handler,
    )
    # colaborador
    app.add_exception_handler(
        colaborador_error.ColaboradorNoEncontradoException,
        colaborador_handler.colaborador_no_existe_handler,
    )
    app.add_exception_handler(
        colaborador_error.ColaboradorCodigoExisteException,
        colaborador_handler.colaborador_codigo_existe_handler,
    )
    app.add_exception_handler(
        colaborador_error.ColaboradorDniExisteException,
        colaborador_handler.colaborador_dni_existe_handler,
    )
    app.add_exception_handler(
        colaborador_error.ColaboradorCorreoExisteException,
        colaborador_handler.colaborador_correo_existe_handler,
    )
    # departamento
    app.add_exception_handler(
        departamento_error.DepartamentoCodigoExisteException,
        departamento_handler.departamento_codigo_existe_handler,
    )
    app.add_exception_handler(
        departamento_error.DepartamentoNoEncontradoException,
        departamento_handler.departamento_no_existe_handler,
    )
    # estado civil
    app.add_exception_handler(
        estado_civil_error.EstadoCivilNoEncontradoError,
        estado_civil_handler.estado_civil_no_encontrado_handler,
    )
    app.add_exception_handler(
        estado_civil_error.EstadoCivilCodigoExisteError,
        estado_civil_handler.estado_civil_codigo_existe_handler,
    )
    # genero
    app.add_exception_handler(
        genero_error.GeneroNoEncontradoError,
        genero_handler.genero_no_encontrado_handler,
    )
    app.add_exception_handler(
        genero_error.GeneroCodigoExisteError,
        genero_handler.genero_codigo_existe_handler,
    )
    # pais
    app.add_exception_handler(
        pais_error.PaisNoEncontradoError, pais_handler.pais_no_encontrado_handler
    )
    app.add_exception_handler(
        pais_error.PaisCodigoExistenteError, pais_handler.pais_codigo_existe_handler
    )
    # ubicacion
    app.add_exception_handler(
        ubicacion_error.UbicacionNoEncontradaException,
        ubicacion_handler.ubicacion_no_encontrada_handler,
    )
