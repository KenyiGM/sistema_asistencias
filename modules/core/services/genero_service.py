from modules.core.models.genero import Genero
from modules.core.repositories.genero_repository import GeneroRepository
from modules.core.errors.genero_error import (
    GeneroNoEncontradoError,
    GeneroCodigoExisteError,
)


class GeneroService:
    def __init__(self, session):
        self.repository = GeneroRepository(session)

    def create_genero(self, genero):
        if self.repository.exist_codigo(genero.codigo):
            raise GeneroCodigoExisteError()
        genero_crear = Genero(**genero.model_dump())
        return self.repository.create(genero_crear)

    def get_all_generos(self):
        return self.repository.get_all()

    def get_all_filters_generos(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        generos, page = self.repository.get_all_filters(limit, offset, order_by, search)
        total = self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return generos, page, total_page

    def get_genero_by_id(self, genero_id):
        return self.repository.get_by_id(genero_id)

    def update_genero(self, genero_id, genero_actualizado):
        genero = self.repository.get_by_id(genero_id)
        if not genero:
            raise GeneroNoEncontradoError()
        if genero_actualizado.codigo and self.repository.exist_codigo(
            genero_actualizado.codigo, exclude_id=genero_id
        ):
            raise GeneroCodigoExisteError()
        return self.repository.update(genero_id, genero_actualizado)

    def change_genero_status(self, genero_id):
        genero = self.repository.get_by_id(genero_id)
        if not genero:
            raise GeneroNoEncontradoError()
        return self.repository.change_status(genero_id)
