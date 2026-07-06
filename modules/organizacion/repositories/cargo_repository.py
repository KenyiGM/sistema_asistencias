from core.utils.base_repository import BaseRepository
from modules.organizacion.models.cargo import Cargo


class CargoRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Cargo, session, search_fields=("nombre",))
