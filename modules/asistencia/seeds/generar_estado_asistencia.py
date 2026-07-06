from databases.database import engine
from sqlmodel import Session
from modules.asistencia.models.estado_asistencia import EstadoAsistencia
from modules.asistencia.enums.estado_asistencia_enum import EstadoAsistenciaEnum
from modules.asistencia.repositories.estado_asistencia_repository import (
    EstadoAsistenciaRepository,
)


def generador_estado_asistencia():
    with Session(engine) as session:
        estado_asistencia_repository = EstadoAsistenciaRepository(session)
        for estado_asistencia in EstadoAsistenciaEnum:
            estado_crear = EstadoAsistencia(
                nombre=estado_asistencia.name,
                descripcion=estado_asistencia.value,
            )
            if not estado_asistencia_repository.exist_by_nombre(estado_crear.nombre):
                estado_asistencia_repository.create(estado_crear)
