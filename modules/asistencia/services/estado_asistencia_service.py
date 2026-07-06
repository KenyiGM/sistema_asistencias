from sqlmodel import Session
from modules.asistencia.models.estado_asistencia import EstadoAsistencia
from modules.asistencia.repositories.estado_asistencia_repository import (
    EstadoAsistenciaRepository,
)
from modules.asistencia.errors.estado_asistencia_error import (
    EstadoAsistenciaNoEncontradaException,
)


class EstadoAsistenciaService:
    def __init__(self, session: Session):
        self.repository = EstadoAsistenciaRepository(session)

    def create_estado_asistencia(self, estado_asistencia):
        estado_asistencia_crear = EstadoAsistencia(
            nombre=estado_asistencia.nombre,
            descripcion=estado_asistencia.descripcion,
        )
        return self.repository.create(estado_asistencia_crear)

    def get_all_estado_asistencias(self):
        return self.repository.get_all()

    def get_all_filters_estado_asistencias(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        estado_asistencias, page = self.repository.get_all_filters(
            limit, offset, order_by, search
        )
        total = self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return estado_asistencias, page, total_page

    def get_estado_asistencia_by_id(self, estado_asistencia_id):
        estado_asistencia = self.repository.get_by_id(estado_asistencia_id)
        if not estado_asistencia:
            raise EstadoAsistenciaNoEncontradaException()
        return estado_asistencia

    def update_estado_asistencia(
        self, estado_asistencia_id, estado_asistencia_actualizada
    ):
        estado_asistencia = self.repository.get_by_id(estado_asistencia_id)
        if not estado_asistencia:
            raise EstadoAsistenciaNoEncontradaException()

        return self.repository.update(
            estado_asistencia_id, estado_asistencia_actualizada
        )

    def change_estado_asistencia_status(self, estado_asistencia_id):
        estado_asistencia = self.repository.get_by_id(estado_asistencia_id)
        if not estado_asistencia:
            raise EstadoAsistenciaNoEncontradaException()
        return self.repository.change_status(estado_asistencia_id)
