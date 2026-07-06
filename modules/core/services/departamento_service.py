from modules.core.models.departamento import Departamento
from modules.core.repositories.departamento_repository import DepartamentoRepository
from modules.core.errors.departamento_error import (
    DepartamentoCodigoExisteException,
    DepartamentoNoEncontradoException
)

class DepartamentoService:
    def __init__(self, session):
        self.repository = DepartamentoRepository(session)
    
    def create_departamento(self, departamento):
        if  self.repository.exist_codigo(departamento.codigo):
            raise DepartamentoCodigoExisteException()
        departamento_crear = Departamento(**departamento.model_dump())
        return  self.repository.create(departamento_crear)
    
    def get_all_departamentos(self):
        return  self.repository.get_all()

    def get_all_filters_departamentos(self, limit=100, offset=0, order_by="creado_en", search=""):
        departamentos, page =  self.repository.get_all_filters(limit, offset, order_by, search)
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return departamentos, page, total_page
    
    def get_departamento_by_id(self, departamento_id):
        return  self.repository.get_by_id(departamento_id)
    
    def update_departamento(self, departamento_id, departamento_actualizado):
        departamento =  self.repository.get_by_id(departamento_id)
        if not departamento:
            raise DepartamentoNoEncontradoException()
        
        if departamento.codigo != departamento_actualizado.codigo:
            if  self.repository.exist_codigo(departamento_actualizado.codigo, exclude_id=departamento_id):
                raise DepartamentoCodigoExisteException()

        return  self.repository.update(departamento_id, departamento_actualizado)

    def change_departamento_status(self, departamento_id):
        departamento =  self.repository.get_by_id(departamento_id)
        if not departamento:
            raise DepartamentoNoEncontradoException()
        return  self.repository.change_status(departamento_id)
    
