from datetime import timedelta

from pwdlib import PasswordHash

from core.utils.jwt import JwtService
from modules.seguridad.repositories.usuario_repository import UsuarioRepository
from modules.seguridad.errors.auth_error import (
    LoginInvalidoException,
    TokenInvalidoException,
)

from modules.seguridad.errors.usuario_error import (
    UsuarioNoEncontradoException,
)


class AutenticacionService:
    def __init__(self, repository: UsuarioRepository):
        self.repository = repository
        self.jwt_service = JwtService()
        self.password_hash = PasswordHash.recommended()

    def generate_token(self, data: dict, expires_delta: timedelta | None = None):
        return self.jwt_service.create_access_token(data, expires_delta)

    def verify_token(self, token):
        payload = self.jwt_service.decode_token(token)
        username = payload.get("sub")
        if not username:
            raise TokenInvalidoException()
        return username

    def get_current_user(self, token):
        username = self.verify_token(token)
        usuario = self.repository.get_by_username(username)
        if not usuario:
            raise UsuarioNoEncontradoException()
        return usuario

    def login(self, usuario):
        usuario_encontrado = self.repository.get_by_username(usuario.username)
        if not usuario_encontrado:
            raise LoginInvalidoException()

        if not self.verificar_password(usuario_encontrado, usuario.password):
            raise LoginInvalidoException()

        access_token = self.generate_token({"sub": usuario_encontrado.username})

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "usuario": usuario_encontrado,
        }

    def verificar_password(self, usuario, password):
        return self.password_hash.verify(password, usuario.password_hashed)
