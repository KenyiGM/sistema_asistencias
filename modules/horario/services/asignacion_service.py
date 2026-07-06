from uuid import UUID
from datetime import date
from sqlmodel import Session
from modules.horario.models.asignacion import Asignacion
from modules.horario.repositories.asignacion_repository import AsignacionRepository
from modules.horario.errors.asignacion_error import (
    AsignacionNoEncontradoException,
    AsignacionFechaInvalidaException,
)
from core.utils.validacion import verificar_fechas_validas


class AsignacionService:
    def __init__(self, session: Session):
        self.repository = AsignacionRepository(session)

    def create_asignacion(self, asignacion):

        if not verificar_fechas_validas(asignacion.fecha_inicio, asignacion.fecha_fin):
            raise AsignacionFechaInvalidaException()

        fecha_actual = date.today()

        if asignacion.es_actual == False:
            if asignacion.fecha_fin == None:
                raise AsignacionFechaInvalidaException()
            if asignacion.fecha_fin >= fecha_actual:
                raise AsignacionFechaInvalidaException()
        else:
            if asignacion.fecha_fin < fecha_actual:
                raise AsignacionFechaInvalidaException()

        asignacion_crear = Asignacion(
            colaborador_id=asignacion.colaborador_id,
            horario_id=asignacion.horario_id,
            fecha_inicio=asignacion.fecha_inicio,
            fecha_fin=asignacion.fecha_fin,
            es_actual=asignacion.es_actual,
        )

        return self.repository.create(asignacion_crear)

    def get_all_asignaciones(self):
        return self.repository.get_all()

    def get_all_filters_asignaciones(self, limit=100, offset=0, order_by="creado_en"):
        asignaciones, page = self.repository.get_all_filters(
            limit=limit,
            offset=offset,
            order_by=order_by,
        )
        total = self.repository.count_all_filters()
        total_page = max(1, (total + limit - 1) // limit)

        return asignaciones, page, total_page

    def get_my_asignacion(self, usuario):
        asignacion = self.repository.get_by_colaborador_id_and_actual(
            usuario.colaborador_id
        )
        if not asignacion:
            raise AsignacionNoEncontradoException()
        return asignacion

    def get_asignacion_by_colaborador_id(self, colaborador_id: UUID):
        asignacion = self.repository.get_by_colaborador_id(colaborador_id)
        if not asignacion:
            raise AsignacionNoEncontradoException()
        return asignacion

    def get_asignacion_by_id(self, asignacion_id):
        asignacion = self.repository.get_by_id(asignacion_id)
        if not asignacion:
            raise AsignacionNoEncontradoException()
        return asignacion

    def update_asignacion(self, asignacion_id, asignacion_actualizado):
        asignacion = self.repository.get_by_id(asignacion_id)
        if not asignacion:
            raise AsignacionNoEncontradoException()

        fecha_actual = date.today()

        if asignacion_actualizado.es_actual == False:
            if asignacion_actualizado.fecha_fin == None:
                raise AsignacionFechaInvalidaException()
            if (
                asignacion_actualizado.fecha_fin >= fecha_actual
                and asignacion_actualizado.fecha_fin != None
            ):
                raise AsignacionFechaInvalidaException()
        else:
            if (
                asignacion_actualizado.fecha_fin < fecha_actual
                and asignacion_actualizado.fecha_fin != None
            ):
                raise AsignacionFechaInvalidaException()

        return self.repository.update(asignacion_id, asignacion_actualizado)

    def change_asignacion_status(self, asignacion_id):
        asignacion = self.repository.get_by_id(asignacion_id)
        if not asignacion:
            raise AsignacionNoEncontradoException()
        return self.repository.change_status(asignacion_id)
