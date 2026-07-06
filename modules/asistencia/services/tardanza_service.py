from sqlmodel import Session
from modules.asistencia.models.tardanza import Tardanza
from modules.asistencia.repositories.tardanza_repository import TardanzaRepository
from modules.asistencia.errors.tardanza_error import TardanzaNoEncontradaException


class TardanzaService:
    def __init__(self, session: Session):
        self.repository = TardanzaRepository(session)

    def create_tardanza(self, tardanza):
        nueva_tardanza = Tardanza(**tardanza.model_dump())
        return  self.repository.create(nueva_tardanza)

    def get_all_tardanzas(self):
        return  self.repository.get_all()

    def get_all_filters_tardanzas(
        self, limit=100, offset=0, order_by="creado_en"
    ):
        tardanzas, page =  self.repository.get_all_filters(limit, offset, order_by)
        total =  self.repository.count_all_filters()
        total_page = max(1, (total + limit - 1) // limit)
        return tardanzas, page, total_page

    def get_my_tardanza(self, usuario):
        tardanza = self.repository.get_by_colaborador_id(usuario.colaborador_id)
        if not tardanza:
            raise TardanzaNoEncontradaException()
        return tardanza

    def get_tardanza_by_id(self, tardanza_id):
        tardanza =  self.repository.get_by_id(tardanza_id)
        if not tardanza:
            raise TardanzaNoEncontradaException()
        return tardanza

    def update_tardanza(self, tardanza_id, tardanza_actualizada):
        tardanza =  self.repository.get_by_id(tardanza_id)
        if not tardanza:
            raise TardanzaNoEncontradaException()
        return  self.repository.update(tardanza_id, tardanza_actualizada)

    def change_tardanza_status(self, tardanza_id):
        tardanza =  self.repository.get_by_id(tardanza_id)
        if not tardanza:
            raise TardanzaNoEncontradaException()
        return  self.repository.change_status(tardanza_id)

    def justificar_tardanza(self, tardanza_id, justificacion):
        tardanza =  self.repository.get_by_id(tardanza_id)
        
        if not tardanza:
            raise TardanzaNoEncontradaException()
        
        tardanza.justificada = True
        tardanza.observacion = justificacion
        
        return  self.repository.update(tardanza_id, tardanza)