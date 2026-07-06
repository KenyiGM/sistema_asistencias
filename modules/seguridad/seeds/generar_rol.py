from databases.database import engine
from sqlmodel import Session
from modules.seguridad.models.rol import Rol
from modules.seguridad.enums.rol_enum import RolEnum
from modules.seguridad.repositories.rol_repository import RolRepository
from core.utils.estandizar_nombre import modificar_texto


def generador_roles():
    with Session(engine) as session:
        rol_repository = RolRepository(session)
        for rol in RolEnum:
            rol_crear = Rol(
                nombre=modificar_texto(rol.name),
                codigo=rol.name,
                descripcion=rol.value,
            )
            if not rol_repository.exist_codigo(rol_crear.codigo):
                rol_repository.create(rol_crear)
