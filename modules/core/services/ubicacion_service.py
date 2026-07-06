from modules.core.models.ubicacion import Ubicacion
from modules.core.repositories.ubicacion_repository import UbicacionRepository
from modules.core.errors.ubicacion_error import UbicacionNoEncontradaException


class UbicacionService:
    def __init__(self, session):
        self.repository = UbicacionRepository(session)

    def create_ubicacion(self, ubicacion):
        ubicacion_crear = Ubicacion(**ubicacion.model_dump())
        return self.repository.create(ubicacion_crear)

    def get_all_ubicaciones(self):
        return self.repository.get_all()

    def get_all_filters_ubicaciones(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        ubicaciones, page = self.repository.get_all_filters(
            limit, offset, order_by, search
        )
        total = self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return ubicaciones, page, total_page

    def get_ubicacion_by_id(self, ubicacion_id):
        return self.repository.get_by_id(ubicacion_id)

    def update_ubicacion(self, ubicacion_id, ubicacion_actualizada):
        ubicacion = self.repository.get_by_id(ubicacion_id)
        if not ubicacion:
            raise UbicacionNoEncontradaException()
        return self.repository.update(ubicacion_id, ubicacion_actualizada)

    def change_ubicacion_status(self, ubicacion_id):
        ubicacion = self.repository.get_by_id(ubicacion_id)
        if not ubicacion:
            raise UbicacionNoEncontradaException()
        return self.repository.change_status(ubicacion_id)
