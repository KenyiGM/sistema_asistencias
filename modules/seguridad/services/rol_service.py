from modules.seguridad.models.rol import Rol
from modules.seguridad.repositories.rol_repository import RolRepository
from modules.seguridad.errors.rol_error import (
    RolNoEncontradoException,
    RolCodigoExistenteException
)

class RolService:
    def __init__(self, repository: RolRepository):
        self.repository = repository
    
    def create_rol(self, rol):
        if  self.repository.exist_codigo(rol.codigo):
            raise RolCodigoExistenteException()
        
        nuevo_rol = Rol(
            nombre=rol.nombre,
            codigo=rol.codigo,
            descripcion=rol.descripcion
        )
        return  self.repository.create(nuevo_rol)
    
    def get_all_roles(self):
        return  self.repository.get_all()
    
    def get_all_filters_roles(self, limit=100, offset=0, order_by="creado_en", search=""):
        roles, page =  self.repository.get_all_filters(limit, offset, order_by, search)
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return roles, page, total_page

    def get_rol_by_id(self, rol_id):
        return  self.repository.get_by_id(rol_id)
    
    def update_rol(self, rol_id, rol_actualizado):
        rol =  self.repository.get_by_id(rol_id)
        if not rol:
            raise RolNoEncontradoException()
        
        if rol.codigo != rol_actualizado.codigo:
            if  self.repository.exist_codigo(rol_actualizado.codigo, exclude_id=rol_id):
                raise RolCodigoExistenteException()
            
        return  self.repository.update(rol_id, rol_actualizado)

    def change_rol_status(self, rol_id):
        rol =  self.repository.get_by_id(rol_id)
        if not rol:
            raise RolNoEncontradoException()
        return  self.repository.change_status(rol_id)
         
        