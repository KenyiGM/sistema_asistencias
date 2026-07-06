from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.horario.models.horario_detalle import HorarioDetalle


class HorarioDetalleRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(HorarioDetalle, session)

    def get_by_horario_id(self, horario_id: int):
        query = select(HorarioDetalle).where(HorarioDetalle.horario_id == horario_id)
        return self.session.exec(query).all()

    def get_by_dia_semana_horario_id(self, horario_id: int, dia_semana: int):
        query = select(HorarioDetalle).where(
            HorarioDetalle.horario_id == horario_id,
            HorarioDetalle.dia_semana == dia_semana,
        )
        return self.session.exec(query).first()
