from core.utils.base_repository import BaseRepository
from modules.organizacion.models.sede import Sede


class SedeRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Sede, session, search_fields=("nombre",))
