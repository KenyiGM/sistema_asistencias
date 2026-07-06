from fastapi import Request
from fastapi.responses import JSONResponse

from modules.horario.errors.horario_error import (
    HorarioNoEncontradoException,
    HorarioExisteException,
)


def horario_no_encontrado_handler(
    request: Request,
    exc: HorarioNoEncontradoException,
):
    return JSONResponse(
        status_code=404,
        content={"message": "Horario no encontrado"},
    )


def horario_existe_handler(
    request: Request,
    exc: HorarioExisteException,
):
    return JSONResponse(
        status_code=409,
        content={"message": "Horario con el nombre proporcionado ya existe"},
    )
