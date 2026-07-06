from core.utils.base_repository import BaseRepository
from modules.core.models.ubicacion import Ubicacion


class UbicacionRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Ubicacion, session, search_fields=("direccion",))
