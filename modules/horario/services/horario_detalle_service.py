from sqlmodel import Session
from core.utils.calculos import calcular_horas_trabajadas
from modules.horario.models.horario_detalle import HorarioDetalle
from modules.horario.repositories.horario_detalle_repository import (
    HorarioDetalleRepository,
)
from modules.horario.errors.horario_detalle_error import (
    HorarioDetalleNoEncontradoException,
)


class HorarioDetalleService:
    def __init__(self, session: Session):
        self.detalle_repository = HorarioDetalleRepository(session)

    def create_horario_detalle(self, horario_detalle):

        cantidad_horas = calcular_horas_trabajadas(
            horario_detalle.hora_inicio, horario_detalle.hora_fin
        )
        
        horario_crear = HorarioDetalle(
            horario_id=horario_detalle.horario_id,
            hora_inicio=horario_detalle.hora_inicio,
            hora_fin=horario_detalle.hora_fin,
            dia_semana=horario_detalle.dia_semana,
            tolerancia_minutos=horario_detalle.tolerancia_minutos,
            cantidad_horas=cantidad_horas,
        )
        return self.detalle_repository.create(horario_crear)

    def get_all_horarios_detalle(self):
        return self.detalle_repository.get_all()

    def get_all_filters_horarios_detalle(
        self, limit=100, offset=0, order_by="creado_en"
    ):
        horarios, page = self.detalle_repository.get_all_filters(
            limit=limit,
            offset=offset,
            order_by=order_by,
        )
        total = self.detalle_repository.count_all_filters()
        total_page = max(1, (total + limit - 1) // limit)

        return horarios, page, total_page

    def get_horario_detalle_by_id(self, horario_id):
        horario = self.detalle_repository.get_by_id(horario_id)
        if not horario:
            raise HorarioDetalleNoEncontradoException()
        return horario

    def update_horario_detalle(self, horario_id, horario_actualizado):
        horario = self.detalle_repository.get_by_id(horario_id)
        if not horario:
            raise HorarioDetalleNoEncontradoException()

        return self.detalle_repository.update(horario_id, horario_actualizado)

    def change_horario_detalle_status(self, horario_id):
        horario = self.detalle_repository.get_by_id(horario_id)
        if not horario:
            raise HorarioDetalleNoEncontradoException()
        return self.detalle_repository.change_status(horario_id)
