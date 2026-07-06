from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.asistencia.models.estado_asistencia import EstadoAsistencia


class EstadoAsistenciaRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(EstadoAsistencia, session, search_fields=("nombre",))

    def get_by_nombre(self, nombre: str):
        query = select(EstadoAsistencia).where(EstadoAsistencia.nombre == nombre)
        return self.session.exec(query).first()

    def exist_by_nombre(self, nombre: str, exclude_id: str = None):
        query = select(EstadoAsistencia).where(EstadoAsistencia.nombre == nombre)
        if exclude_id:
            query = query.where(EstadoAsistencia.id != exclude_id)
        return self.session.exec(query).first() is not None