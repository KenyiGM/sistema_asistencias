from core.utils.base_repository import BaseRepository
from modules.core.models.pais import Pais


class PaisRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Pais, session, search_fields=("nombre", "codigo"))

    def exist_codigo(self, codigo: str, exclude_id: str | None = None) -> bool:
        from sqlmodel import select
        query = select(Pais).where(Pais.codigo == codigo)
        if exclude_id:
            query = query.where(Pais.id != exclude_id)
        return self.session.exec(query).first() is not None
