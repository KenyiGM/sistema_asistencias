from modules.organizacion.models.empresa import Empresa
from modules.organizacion.repositories.empresa_repository import EmpresaRepository
from modules.organizacion.errors.empresa_error import EmpresaNoEncontradaException

class EmpresaService:
    def __init__(self, repository: EmpresaRepository):
        self.repository = repository

    def create_empresa(self, empresa):
        nueva_empresa = Empresa(**empresa.model_dump())
        return  self.repository.create(nueva_empresa)

    def get_all_empresas(self):
        return  self.repository.get_all()

    def get_all_filters_empresas(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        empresas, page =  self.repository.get_all_filters(limit, offset, order_by, search)
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return empresas, page, total_page

    def get_empresa_by_id(self, empresa_id):
        return  self.repository.get_by_id(empresa_id)

    def update_empresa(self, empresa_id, empresa_actualizada):
        empresa =  self.repository.get_by_id(empresa_id)
        if not empresa:
            raise EmpresaNoEncontradaException()
        return  self.repository.update(empresa_id, empresa_actualizada)

    def change_empresa_status(self, empresa_id):
        empresa =  self.repository.get_by_id(empresa_id)
        if not empresa:
            raise EmpresaNoEncontradaException()
        return  self.repository.change_status(empresa_id)
