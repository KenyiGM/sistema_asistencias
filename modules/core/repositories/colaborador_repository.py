from sqlmodel import select

from core.utils.base_repository import BaseRepository
from modules.core.models.colaborador import Colaborador


class ColaboradorRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(
            Colaborador,
            session,
            search_fields=("nombre", "apellido", "correo", "dni"),
        )

    def exist_correo(self, correo, exclude_id=None):
        query = select(Colaborador).where(Colaborador.correo == correo)
        if exclude_id:
            query = query.where(Colaborador.id != exclude_id)
        return self.session.exec(query).first() is not None

    def exist_dni(self, dni, exclude_id=None):
        query = select(Colaborador).where(Colaborador.dni == dni)
        if exclude_id:
            query = query.where(Colaborador.id != exclude_id)
        return self.session.exec(query).first() is not None

    def exist_codigo(self, codigo, exclude_id=None):
        query = select(Colaborador).where(Colaborador.codigo == codigo)
        if exclude_id:
            query = query.where(Colaborador.id != exclude_id)
        return self.session.exec(query).first() is not None
