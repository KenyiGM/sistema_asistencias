from uuid import UUID
from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.horario.models.asignacion import Asignacion


class AsignacionRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Asignacion, session)

    def get_by_colaborador_id(self, colaborador_id: int):
        query = select(Asignacion).where(Asignacion.colaborador_id == colaborador_id)
        return self.session.exec(query).all()

    def get_by_colaborador_id_and_actual(self, colaborador_id: UUID):
        query = select(Asignacion).where(
            Asignacion.colaborador_id == colaborador_id,
            Asignacion.es_actual == True,
        )
        return self.session.exec(query).first()
