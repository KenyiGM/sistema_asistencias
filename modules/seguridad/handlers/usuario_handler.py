from fastapi import Request
from fastapi.responses import JSONResponse

from modules.seguridad.errors.usuario_error import (
    UsuarioNoEncontradoException,
    UsuarioUsernameExistenteException,
)


def usuario_no_encontrado_handler(request: Request, exc: UsuarioNoEncontradoException):
    return JSONResponse(status_code=404, content={"message": "Usuario no encontrado"})


def usuario_username_existe_handler(
    request: Request, exc: UsuarioUsernameExistenteException
):
    return JSONResponse(
        status_code=409,
        content={"message": "Usuario con el username proporcionado ya existe"},
    )
