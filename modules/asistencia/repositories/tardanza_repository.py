from sqlmodel import Session

from core.utils.base_repository import BaseRepository
from modules.asistencia.models.tardanza import Tardanza


class TardanzaRepository(BaseRepository):
    def __init__(self, session: Session):
        super().__init__(Tardanza, session)
