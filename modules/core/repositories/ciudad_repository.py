from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.core.models.ciudad import Ciudad


class CiudadRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Ciudad, session, search_fields=("nombre",))

    def exist_codigo_postal(self, codigo_postal, exclude_id=None):
        query = select(Ciudad).where(Ciudad.codigo_postal == codigo_postal)
        if exclude_id is not None:
            query = query.where(Ciudad.id != exclude_id)
        result = self.session.exec(query)
        return result.first() is not None
