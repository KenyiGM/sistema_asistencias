from modules.organizacion.models.area import Area
from modules.organizacion.repositories.area_repository import AreaRepository
from modules.organizacion.errors.area_error import AreaNoEncontradaException

class AreaService:
    def __init__(self, repository: AreaRepository):
        self.repository = repository

    def create_area(self, area):
        nueva_area = Area(**area.model_dump())
        return  self.repository.create(nueva_area)

    def get_all_areas(self):
        return  self.repository.get_all()

    def get_all_filters_areas(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        areas, page =  self.repository.get_all_filters(limit, offset, order_by, search)
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return areas, page, total_page

    def get_area_by_id(self, area_id):
        return  self.repository.get_by_id(area_id)

    def update_area(self, area_id, area_actualizada):
        area =  self.repository.get_by_id(area_id)
        if not area:
            raise AreaNoEncontradaException()
        return  self.repository.update(area_id, area_actualizada)

    def change_area_status(self, area_id):
        area =  self.repository.get_by_id(area_id)
        if not area:
            raise AreaNoEncontradaException()
        return  self.repository.change_status(area_id)
