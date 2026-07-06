from sqlmodel import select
from core.utils.base_repository import BaseRepository
from modules.core.models.genero import Genero


class GeneroRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Genero, session, search_fields=("nombre", "codigo"))

    def exist_codigo(self, codigo: str, exclude_id=None) -> bool:
        query = select(Genero).where(Genero.codigo == codigo)
        if exclude_id is not None:
            query = query.where(Genero.id != exclude_id)
        return self.session.exec(query).first() is not None
