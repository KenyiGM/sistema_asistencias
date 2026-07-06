from fastapi import Request
from fastapi.responses import JSONResponse

from modules.horario.errors.horario_detalle_error import (
    HorarioDetalleNoEncontradoException,
)


def horario_detalle_no_encontrado_handler(
    request: Request,
    exc: HorarioDetalleNoEncontradoException,
):
    return JSONResponse(
        status_code=404,
        content={"message": "Detalle de horario no encontrado"},
    )
