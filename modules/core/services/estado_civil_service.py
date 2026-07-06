from modules.core.models.estado_civil import EstadoCivil
from modules.core.repositories.estado_civil_repository import EstadoCivilRepository
from modules.core.errors.estado_civil_error import (
    EstadoCivilNoEncontradoError,
    EstadoCivilCodigoExisteError
)

class EstadoCivilService:
    def __init__(self, session):
        self.repository = EstadoCivilRepository(session)
    
    def create_estado_civil(self, estado_civil):

        if  self.repository.exist_by_codigo(estado_civil.codigo):
            raise EstadoCivilCodigoExisteError()

        estado_civil_crear = EstadoCivil(**estado_civil.model_dump())
        return  self.repository.create(estado_civil_crear)
    
    def get_all_estados_civiles(self):
        return  self.repository.get_all()

    def get_all_filters_estados_civiles(self, limit=100, offset=0, order_by="creado_en", search=""):
        estados_civiles, page =  self.repository.get_all_filters(limit, offset, order_by, search)
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return estados_civiles, page, total_page
    
    def get_estado_civil_by_id(self, estado_civil_id):
        return  self.repository.get_by_id(estado_civil_id)
    
    def update_estado_civil(self, estado_civil_id, estado_civil_actualizado):
        estado_civil =  self.repository.get_by_id(estado_civil_id)
        if not estado_civil:
            raise EstadoCivilNoEncontradoError()
        
        if estado_civil.codigo != estado_civil_actualizado.codigo:
            if  self.repository.exist_by_codigo(estado_civil_actualizado.codigo, exclude_id=estado_civil_id):
                raise EstadoCivilCodigoExisteError()

        return  self.repository.update(estado_civil_id, estado_civil_actualizado)

    def change_estado_civil_status(self, estado_civil_id):
        estado_civil =  self.repository.get_by_id(estado_civil_id)
        if not estado_civil:
            raise EstadoCivilNoEncontradoError()
        return  self.repository.change_status(estado_civil_id)
    
