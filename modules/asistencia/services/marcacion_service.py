from sqlmodel import Session
from modules.asistencia.models.marcacion import Marcacion
from modules.asistencia.repositories.marcacion_repository import MarcacionRepository
from modules.asistencia.repositories.tipo_marcacion_repository import (
    TipoMarcacionRepository,
)
from modules.asistencia.errors.marcacion_error import (
    MarcacionNoEncontradaException,
    MarcacionConsecutivaInvalidaException,
    MarcacionInicioInvalidoException,
)
from modules.asistencia.enums.tipo_marcacion_enum import TipoMarcacionEnum


class MarcacionService:
    def __init__(self, session: Session):
        self.repository = MarcacionRepository(session)
        self.tipo_marcacion_repository = TipoMarcacionRepository(session)

    def create_marcacion(self, marcacion):

        ultima_marcacion = self.repository.get_ultima_marcacion_colaborador(
            marcacion.colaborador_id
        )
        tipo_ingreso = self.tipo_marcacion_repository.get_by_nombre(
            TipoMarcacionEnum.INGRESO.name
        )

        if not ultima_marcacion:
            if marcacion.tipo_marcacion_id != tipo_ingreso.id:
                raise MarcacionInicioInvalidoException()

        # Cuando marcaste ya no se puede marcar otra vez del mismo tipo
        if ultima_marcacion.tipo_marcacion_id == marcacion.tipo_marcacion_id:
            raise MarcacionConsecutivaInvalidaException()

        marcacion_crear = Marcacion(
            hora_marcado=marcacion.hora_marcado,
            tipo_marcacion_id=marcacion.tipo_marcacion_id,
            colaborador_id=marcacion.colaborador_id,
        )

        return self.repository.create(marcacion_crear)

    def get_all_marcaciones(self):
        return self.repository.get_all()

    def get_all_filters_marcaciones(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        marcaciones, page = self.repository.get_all_filters(
            limit, offset, order_by, search
        )
        total = self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)
        return marcaciones, page, total_page

    def get_marcacion_by_id(self, marcacion_id):
        marcacion = self.repository.get_by_id(marcacion_id)
        if not marcacion:
            raise MarcacionNoEncontradaException()
        return marcacion

    def update_marcacion(self, marcacion_id, marcacion_actualizada):
        marcacion = self.repository.get_by_id(marcacion_id)

        if not marcacion:
            raise MarcacionNoEncontradaException()

        return self.repository.update(marcacion_id, marcacion_actualizada)

    def change_marcacion_status(self, marcacion_id):
        marcacion = self.repository.get_by_id(marcacion_id)
        if not marcacion:
            raise MarcacionNoEncontradaException()
        return self.repository.change_status(marcacion_id)
