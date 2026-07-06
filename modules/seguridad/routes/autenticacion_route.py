from typing import Annotated

from fastapi import APIRouter, Depends
from sqlmodel import Session

from databases.database import get_session

from modules.seguridad.repositories.usuario_repository import UsuarioRepository
from modules.seguridad.schemas.token_schema import LoginSchema, TokenSchema

from modules.seguridad.services.autenticacion_service import AutenticacionService

auth_route = APIRouter(tags=["autorizaciones"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_autenticacion_service(session: SessionDep) -> AutenticacionService:
    return AutenticacionService(UsuarioRepository(session))


ServiceDep = Annotated[AutenticacionService, Depends(get_autenticacion_service)]


@auth_route.post("/login")
def login(
    login: LoginSchema,
    service: ServiceDep,
) -> TokenSchema:
    return service.login(login)
