from modules.organizacion.models.cargo import Cargo
from modules.organizacion.repositories.cargo_repository import CargoRepository
from modules.organizacion.errors.cargo_error import CargoNoEncontradoException


class CargoService:
    def __init__(self, repository: CargoRepository):
        self.repository = repository

    def create_cargo(self, cargo):
        nuevo_cargo = Cargo(**cargo.model_dump())
        return self.repository.create(nuevo_cargo)

    def get_all_cargos(self):
        return self.repository.get_all()

    def get_all_filters_cargos(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        cargos, page = self.repository.get_all_filters(limit, offset, order_by, search)
        total = self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return cargos, page, total_page

    def get_cargo_by_id(self, cargo_id):
        return self.repository.get_by_id(cargo_id)

    def update_cargo(self, cargo_id, cargo_actualizado):
        cargo = self.repository.get_by_id(cargo_id)
        if not cargo:
            raise CargoNoEncontradoException()
        return self.repository.update(cargo_id, cargo_actualizado)

    def change_cargo_status(self, cargo_id):
        cargo = self.repository.get_by_id(cargo_id)
        if not cargo:
            raise CargoNoEncontradoException()
        return self.repository.change_status(cargo_id)
