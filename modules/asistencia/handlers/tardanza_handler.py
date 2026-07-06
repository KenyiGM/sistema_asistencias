from fastapi import Request
from fastapi.responses import JSONResponse

from modules.asistencia.errors.tardanza_error import TardanzaNoEncontradaException


def tardanza_no_encontrada_handler(
    request: Request, exc: TardanzaNoEncontradaException
):
    return JSONResponse(status_code=404, content={"message": "Tardanza no encontrada"})
