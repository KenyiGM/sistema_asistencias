from modules.organizacion.models.sede import Sede
from modules.organizacion.repositories.sede_repository import SedeRepository
from modules.organizacion.errors.sede_error import SedeNoEncontradaException


class SedeService:
    def __init__(self, repository: SedeRepository):
        self.repository = repository

    def create_sede(self, sede):
        nueva_sede = Sede(**sede.model_dump())
        return  self.repository.create(nueva_sede)

    def get_all_sedes(self):
        return  self.repository.get_all()

    def get_all_filters_sedes(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        sedes, page =  self.repository.get_all_filters(
            limit, offset, order_by, search
        )
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return sedes, page, total_page

    def get_sede_by_id(self, sede_id):
        return  self.repository.get_by_id(sede_id)

    def update_sede(self, sede_id, sede_actualizada):
        sede =  self.repository.get_by_id(sede_id)
        if not sede:
            raise SedeNoEncontradaException()
        return  self.repository.update(sede_id, sede_actualizada)

    def change_sede_status(self, sede_id):
        sede =  self.repository.get_by_id(sede_id)
        if not sede:
            raise SedeNoEncontradaException()
        return  self.repository.change_status(sede_id)
