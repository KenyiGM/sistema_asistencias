from databases.database import engine
from sqlmodel import Session
from modules.asistencia.models.tipo_marcacion import TipoMarcacion
from modules.asistencia.enums.tipo_marcacion_enum import TipoMarcacionEnum
from modules.asistencia.repositories.tipo_marcacion_repository import (
    TipoMarcacionRepository,
)


def generador_tipo_marcacion():
    with Session(engine) as session:
        tipo_marcacion_repository = TipoMarcacionRepository(session)
        for tipo_marcacion in TipoMarcacionEnum:
            rol_crear = TipoMarcacion(
                nombre=tipo_marcacion.name,
                descripcion=tipo_marcacion.value,
            )
            if not tipo_marcacion_repository.exist_nombre(rol_crear.nombre):
                tipo_marcacion_repository.create(rol_crear)
