from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.core.models.estado_civil import EstadoCivil


class EstadoCivilRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(EstadoCivil, session, search_fields=("nombre", "codigo"))

    def exist_by_codigo(self, codigo, exclude_id=None):
        query = select(EstadoCivil).where(EstadoCivil.codigo == codigo)
        if exclude_id is not None:
            query = query.where(EstadoCivil.id != exclude_id)
        return self.session.exec(query).first() is not None
