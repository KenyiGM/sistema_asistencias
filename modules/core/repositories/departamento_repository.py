from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.core.models.departamento import Departamento


class DepartamentoRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Departamento, session, search_fields=("nombre", "codigo"))

    def exist_codigo(self, codigo, exclude_id=None):
        query = select(Departamento).where(Departamento.codigo == codigo)
        if exclude_id:
            query = query.where(Departamento.id != exclude_id)
        return self.session.exec(query).first() is not None
