from sqlmodel import Session
from modules.core.models.ciudad import Ciudad
from modules.core.repositories.ciudad_repository import CiudadRepository
from modules.core.errors.ciudad_error import (
    CiudadNoEncontradaException,
    CodigoPostalExisteException,
)


class CiudadService:
    def __init__(self, session: Session):
        self.repository = CiudadRepository(session)

    def create_ciudad(self, ciudad):
        if self.repository.exist_codigo_postal(ciudad.codigo_postal):
            raise CodigoPostalExisteException()
        ciudad_crear = Ciudad(
            nombre=ciudad.nombre,
            codigo_postal=ciudad.codigo_postal,
            departamento_id=ciudad.departamento_id,
        )
        return self.repository.create(ciudad_crear)

    def get_all_ciudades(self):
        return self.repository.get_all()

    def get_all_filters_ciudades(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        ciudades, page = self.repository.get_all_filters(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
        )
        total = self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)

        return ciudades, page, total_page

    def get_ciudad_by_id(self, ciudad_id):
        ciudad = self.repository.get_by_id(ciudad_id)
        if not ciudad:
            raise CiudadNoEncontradaException()
        return ciudad

    def update_ciudad(self, ciudad_id, ciudad_actualizada):
        ciudad = self.repository.get_by_id(ciudad_id)
        if not ciudad:
            raise CiudadNoEncontradaException()

        if ciudad_actualizada.codigo_postal and self.repository.exist_codigo_postal(
            ciudad_actualizada.codigo_postal, exclude_id=ciudad_id
        ):
            raise CodigoPostalExisteException()

        return self.repository.update(ciudad_id, ciudad_actualizada)

    def change_ciudad_status(self, ciudad_id):
        ciudad = self.repository.get_by_id(ciudad_id)
        if not ciudad:
            raise CiudadNoEncontradaException()
        return self.repository.change_status(ciudad_id)
