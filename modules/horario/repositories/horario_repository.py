from sqlalchemy.orm import selectinload
from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.horario.models.horario import Horario


class HorarioRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Horario, session, search_fields=("nombre",))

    def exist_nombre(self, nombre: str, exclude_id=None) -> bool:
        query = select(Horario).where(Horario.nombre == nombre)
        if exclude_id:
            query = query.where(Horario.id != exclude_id)
        return self.session.exec(query).first() is not None

    def get_by_detalle(self):
        query = select(Horario).options(selectinload(Horario.horario_detalles))
        return self.session.exec(query).all()
