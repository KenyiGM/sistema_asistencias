from uuid import UUID
from sqlmodel import select, Session
from datetime import date

from core.utils.base_repository import BaseRepository
from modules.asistencia.models.asistencia import Asistencia


class AsistenciaRepository(BaseRepository):
    def __init__(self, session: Session):
        super().__init__(Asistencia, session)

    def get_by_colaborador_id_and_fecha(self, colaborador_id: UUID, fecha):
        return self.session.exec(
            select(Asistencia).where(
                Asistencia.colaborador_id == colaborador_id,
                Asistencia.fecha == fecha,
            )
        ).first()

    def exist_asistencia_fecha(self, colaborador_id: UUID, fecha: date):
        return (
            self.session.exec(
                select(Asistencia).where(
                    Asistencia.colaborador_id == colaborador_id,
                    Asistencia.fecha == fecha,
                )
            ).first()
            is not None
        )
