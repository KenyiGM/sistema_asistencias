from core.utils.base_repository import BaseRepository
from modules.organizacion.models.empresa import Empresa


class EmpresaRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Empresa, session, search_fields=("nombre", "ruc"))
