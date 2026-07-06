from fastapi import Request
from fastapi.responses import JSONResponse

from modules.seguridad.errors.auth_error import (
    LoginInvalidoException,
    TokenInvalidoException,
)


def login_invalido_handler(request: Request, exc: LoginInvalidoException):
    return JSONResponse(status_code=401, content={"message": "Credenciales inválidas"})


def token_invalido_handler(request: Request, exc: TokenInvalidoException):
    return JSONResponse(status_code=401, content={"message": "Token inválido"})
