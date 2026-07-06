from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.asistencia.models.tipo_marcacion import TipoMarcacion


class TipoMarcacionRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(TipoMarcacion, session, search_fields=("nombre",))

    def get_by_nombre(self, nombre: str):
        query = select(TipoMarcacion).where(TipoMarcacion.nombre == nombre)
        return self.session.exec(query).first()
    
    def exist_nombre(self, nombre: str, exclude_id: str = None):
        query = select(TipoMarcacion).where(TipoMarcacion.nombre == nombre)
        if exclude_id:
            query = query.where(TipoMarcacion.id != exclude_id)
        return self.session.exec(query).first() is not None