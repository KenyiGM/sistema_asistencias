from sqlmodel import select
from core.utils.base_repository import BaseRepository
from modules.seguridad.models.rol import Rol


class RolRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(Rol, session, search_fields=("nombre", "codigo", "descripcion"))

    def exist_codigo(self, codigo: str, exclude_id=None) -> bool:
        query = select(Rol).where(Rol.codigo == codigo)
        if exclude_id:
            query = query.where(Rol.id != exclude_id)
        return self.session.exec(query).first() is not None
