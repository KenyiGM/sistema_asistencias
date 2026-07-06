from .handlers import auth_handler, rol_handler, usuario_handler
from modules.seguridad.errors import auth_error, rol_error, usuario_error

from fastapi import FastAPI


def seguridad_exceptions_handlers(app: FastAPI):
    # auth
    app.add_exception_handler(
        auth_error.LoginInvalidoException, auth_handler.login_invalido_handler
    )
    app.add_exception_handler(
        auth_error.TokenInvalidoException, auth_handler.token_invalido_handler
    )
    # rol
    app.add_exception_handler(
        rol_error.RolNoEncontradoException, rol_handler.rol_no_encontrado_handler
    )
    app.add_exception_handler(
        rol_error.RolCodigoExistenteException, rol_handler.rol_existe_handler
    )
    # usuario
    app.add_exception_handler(
        usuario_error.UsuarioNoEncontradoException,
        usuario_handler.usuario_no_encontrado_handler,
    )
    app.add_exception_handler(
        usuario_error.UsuarioUsernameExistenteException,
        usuario_handler.usuario_username_existe_handler,
    )
