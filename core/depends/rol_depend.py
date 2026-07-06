from typing import Annotated, Callable

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlmodel import Session

from databases.database import get_session
from modules.seguridad.repositories.usuario_repository import UsuarioRepository
from modules.seguridad.services.autenticacion_service import AutenticacionService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

SessionDep = Annotated[Session, Depends(get_session)]
TokenDep = Annotated[str, Depends(oauth2_scheme)]


def get_auth_service(session: SessionDep) -> AutenticacionService:
    repository = UsuarioRepository(session)
    return AutenticacionService(repository)


def get_current_user(
    token: TokenDep,
    session: SessionDep,
):
    auth_service = get_auth_service(session)
    try:
        return auth_service.get_current_user(token)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
        ) from exc


def require_role(*roles: list[str]) -> Callable:
    def checker(
        current_user=Depends(get_current_user),
    ):
        rol_codigo = current_user.rol.codigo
        allowed_roles = roles[0] if roles and isinstance(roles[0], list) else roles
        if rol_codigo not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No autorizado",
            )
        return current_user

    return checker
