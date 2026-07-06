from sqlmodel import Session
from modules.horario.models.horario import Horario
from modules.horario.repositories.horario_repository import HorarioRepository
from modules.horario.errors.horario_error import (
    HorarioNoEncontradoException,
    HorarioExisteException,
)


class HorarioService:
    def __init__(self, session: Session):
        self.repository = HorarioRepository(session)

    def create_horario(self, horario):
        if  self.repository.exist_nombre(horario.nombre):
            raise HorarioExisteException()

        horario_crear = Horario(
            nombre=horario.nombre,
            descripcion=horario.descripcion,
        )
        return  self.repository.create(horario_crear)

    def get_all_horarios(self):
        return  self.repository.get_all()

    def get_all_filters_horarios(
        self, limit=100, offset=0, order_by="creado_en", search=""
    ):
        horarios, page =  self.repository.get_all_filters(
            limit=limit,
            offset=offset,
            order_by=order_by,
            search=search,
        )
        total =  self.repository.count_all_filters(search)
        total_page = max(1, (total + limit - 1) // limit)

        return horarios, page, total_page

    def get_horario_by_id(self, horario_id):
        horario =  self.repository.get_by_id(horario_id)
        if not horario:
            raise HorarioNoEncontradoException()
        return horario

    def update_horario(self, horario_id, horario_actualizado):
        horario =  self.repository.get_by_id(horario_id)
        if not horario:
            raise HorarioNoEncontradoException()

        if horario_actualizado.nombre and  self.repository.exist_nombre(
            horario_actualizado.nombre, exclude_id=horario_id
        ):
            raise HorarioExisteException()

        return  self.repository.update(horario_id, horario_actualizado)

    def change_horario_status(self, horario_id):
        horario =  self.repository.get_by_id(horario_id)
        if not horario:
            raise HorarioNoEncontradoException()
        return  self.repository.change_status(horario_id)
