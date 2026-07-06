from core.utils.base_repository import BaseRepository
from modules.organizacion.models.area import Area


class AreaRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Area, session, search_fields=("nombre",))
