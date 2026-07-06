from modules.core.models.pais import Pais
from modules.core.repositories.pais_repository import PaisRepository
from modules.core.errors.pais_error import (
    PaisNoEncontradoError,
    PaisCodigoExistenteError
)

class PaisService:
    def __init__(self, session):
        self.repository = PaisRepository(session)
    
    def create_pais(self, pais):
        if  self.repository.exist_codigo(pais.codigo):
            raise PaisCodigoExistenteError()
        pais_crear = Pais(**pais.model_dump())
        return  self.repository.create(pais_crear)
    
    def get_all_paises(self):
        return  self.repository.get_all()

    def get_all_filters_paises(self, limit=100, offset=0, order_by="creado_en", search=""):
        paises, page =  self.repository.get_all_filters(limit, offset, order_by, search)
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return paises, page, total_page
    
    def get_pais_by_id(self, pais_id):
        return  self.repository.get_by_id(pais_id)
    
    def update_pais(self, pais_id, pais_actualizado):
        pais =  self.repository.get_by_id(pais_id)
        if not pais:
            raise PaisNoEncontradoError()
        if pais_actualizado.codigo and  self.repository.exist_codigo(pais_actualizado.codigo, exclude_id=pais_id):
            raise PaisCodigoExistenteError()
        return  self.repository.update(pais_id, pais_actualizado)

    def change_pais_status(self, pais_id):
        pais =  self.repository.get_by_id(pais_id)
        if not pais:
            raise PaisNoEncontradoError()
        return  self.repository.change_status(pais_id)
    
