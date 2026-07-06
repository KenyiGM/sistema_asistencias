from sqlmodel import Session
from modules.asistencia.models.tipo_marcacion import TipoMarcacion
from modules.asistencia.repositories.tipo_marcacion_repository import TipoMarcacionRepository
from modules.asistencia.errors.tipo_marcacion_error import TipoMarcacionNoEncontradaException

class TipoMarcacionService:
    def __init__(self, session: Session):
        self.repository = TipoMarcacionRepository(session)

    def create_tipo_marcacion(self, tipo_marcacion):
        tipo_marcacion_crear = TipoMarcacion(
            nombre=tipo_marcacion.nombre,
            descripcion=tipo_marcacion.descripcion,
        )
        return  self.repository.create(tipo_marcacion_crear)
    
    def get_all_tipo_marcaciones(self):
        return  self.repository.get_all()
    
    def get_all_filters_tipo_marcaciones(self, limit=100, offset=0, order_by="creado_en", search=""):
        tipo_marcaciones, page =  self.repository.get_all_filters(limit, offset, order_by, search)
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return tipo_marcaciones, page, total_page
    
    def get_tipo_marcacion_by_id(self, tipo_marcacion_id):
        tipo_marcacion =  self.repository.get_by_id(tipo_marcacion_id)
        if not tipo_marcacion:
            raise TipoMarcacionNoEncontradaException()
        return tipo_marcacion
    
    def update_tipo_marcacion(self, tipo_marcacion_id, tipo_marcacion_actualizada):
        tipo_marcacion =  self.repository.get_by_id(tipo_marcacion_id)
        if not tipo_marcacion:
            raise TipoMarcacionNoEncontradaException()

        return  self.repository.update(tipo_marcacion_id, tipo_marcacion_actualizada)
    
    def change_tipo_marcacion_status(self, tipo_marcacion_id):
        tipo_marcacion =  self.repository.get_by_id(tipo_marcacion_id)
        if not tipo_marcacion:
            raise TipoMarcacionNoEncontradaException()
        return  self.repository.change_status(tipo_marcacion_id)