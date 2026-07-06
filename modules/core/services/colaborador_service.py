from modules.core.models.colaborador import Colaborador
from modules.core.repositories.colaborador_repository import ColaboradorRepository

from modules.core.errors.colaborador_error import (
    ColaboradorNoEncontradoException,
    ColaboradorCodigoExisteException,
    ColaboradorCorreoExisteException,
    ColaboradorDniExisteException,
)


class ColaboradorService:
    def __init__(self, session):
        self.repository = ColaboradorRepository(session)

    def create_colaborador(self, colaborador):

        if self.repository.exist_correo(colaborador.correo):
            raise ColaboradorCorreoExisteException()

        if self.repository.exist_dni(colaborador.dni):
            raise ColaboradorDniExisteException()

        if self.repository.exist_codigo(colaborador.codigo):
            raise ColaboradorCodigoExisteException()

        nuevo_colaborador = Colaborador(
            codigo=colaborador.codigo,
            nombre=colaborador.nombre,
            apellido=colaborador.apellido,
            fecha_nacimiento=colaborador.fecha_nacimiento,
            correo=colaborador.correo,
            telefono=colaborador.telefono,
            dni=colaborador.dni,
            cargo_id=colaborador.cargo_id,
            genero_id=colaborador.genero_id,
            estado_civil_id=colaborador.estado_civil_id,
            lugar_nacimiento_id=colaborador.lugar_nacimiento_id,
        )

        return self.repository.create(nuevo_colaborador)

    def get_all_colaboradores(self):
        return self.repository.get_all()

    def get_all_filters_colaboradores(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        colaboradores, page = self.repository.get_all_filters(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
        )
        total = self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return colaboradores, page, total_page

    def get_colaborador_by_id(self, colaborador_id):
        return self.repository.get_by_id(colaborador_id)

    def update_colaborador(self, colaborador_id, colaborador_actualizado):
        colaborador = self.repository.get_by_id(colaborador_id)
        if not colaborador:
            raise ColaboradorNoEncontradoException()

        if colaborador_actualizado.correo and self.repository.exist_correo(
            colaborador_actualizado.correo, exclude_id=colaborador_id
        ):
            raise ColaboradorCorreoExisteException()

        if colaborador_actualizado.dni and self.repository.exist_dni(
            colaborador_actualizado.dni, exclude_id=colaborador_id
        ):
            raise ColaboradorDniExisteException()

        if colaborador_actualizado.codigo and self.repository.exist_codigo(
            colaborador_actualizado.codigo, exclude_id=colaborador_id
        ):
            raise ColaboradorCodigoExisteException()

        return self.repository.update(colaborador_id, colaborador_actualizado)

    def change_colaborador_status(self, colaborador_id):
        colaborador = self.repository.get_by_id(colaborador_id)
        if not colaborador:
            raise ColaboradorNoEncontradoException()
        return self.repository.change_status(colaborador_id)
