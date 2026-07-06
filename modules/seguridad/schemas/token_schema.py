from pydantic import BaseModel

from modules.seguridad.schemas.usuario_schema import UsuarioViewSchema


class TokenSchema(BaseModel):
    access_token: str
    token_type: str
    usuario: UsuarioViewSchema


class TokenDataSchema(BaseModel):
    username: str | None = None


class LoginSchema(BaseModel):
    username: str
    password: str
