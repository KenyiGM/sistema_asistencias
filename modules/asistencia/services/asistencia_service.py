from modules.asistencia.models.tardanza import Tardanza
from datetime import datetime, timedelta

from sqlmodel import Session
from modules.asistencia.models.asistencia import Asistencia
from modules.asistencia.models.marcacion import Marcacion

from modules.asistencia.repositories.asistencia_repository import AsistenciaRepository
from modules.asistencia.repositories.estado_asistencia_repository import (
    EstadoAsistenciaRepository,
)
from modules.asistencia.repositories.marcacion_repository import MarcacionRepository
from modules.asistencia.repositories.tipo_marcacion_repository import (
    TipoMarcacionRepository,
)
from modules.asistencia.repositories.tardanza_repository import TardanzaRepository
from modules.horario.repositories.asignacion_repository import AsignacionRepository
from modules.horario.repositories.horario_detalle_repository import (
    HorarioDetalleRepository,
)
from modules.asistencia.errors.asistencia_error import (
    AsistenciaNoGeneradoException,
    AsistenciaSinHorarioHoyException,
    AsistenciaMarcadaException,
    AsistenciaYaGeneradaException,
    AsistenciaFaltaException
)

from modules.asistencia.enums.estado_asistencia_enum import EstadoAsistenciaEnum
from modules.asistencia.enums.tipo_marcacion_enum import TipoMarcacionEnum

from core.utils.calculos import calcular_tardanza


class AsistenciaService:
    def __init__(self, session: Session):
        self.asistencia_repository = AsistenciaRepository(session)
        self.marcacion_repository = MarcacionRepository(session)
        self.asignacion_repository = AsignacionRepository(session)
        self.horario_detalle_repository = HorarioDetalleRepository(session)
        self.tipo_marcacion_repository = TipoMarcacionRepository(session)
        self.tardanza_repository = TardanzaRepository(session)
        self.estado_asistencia_repository = EstadoAsistenciaRepository(session)

    def _load_static_data(self):
        self._entrada_tipo_marcacion = self.tipo_marcacion_repository.get_by_nombre(
            TipoMarcacionEnum.INGRESO.name
        )
        self._salida_tipo_marcacion = self.tipo_marcacion_repository.get_by_nombre(
            TipoMarcacionEnum.SALIDA.name
        )
        self._temprano_estado_asistencia = (
            self.estado_asistencia_repository.get_by_nombre(
                EstadoAsistenciaEnum.TEMPRANO.name
            )
        )
        self._tarde_estado_asistencia = self.estado_asistencia_repository.get_by_nombre(
            EstadoAsistenciaEnum.TARDE.name
        )
        self._puntual_estado_asistencia = (
            self.estado_asistencia_repository.get_by_nombre(
                EstadoAsistenciaEnum.PUNTUAL.name
            )
        )
        self._falta_estado_asistencia = self.estado_asistencia_repository.get_by_nombre(
            EstadoAsistenciaEnum.FALTA.name
        )

    def generar_asistencia_hoy(self, usuario):
        self._load_static_data()

        fecha_actual = datetime.now().date()
        
        asistencia_fecha = self.asistencia_repository.get_by_colaborador_id_and_fecha(
            usuario.colaborador_id, fecha_actual
        )
        
        if asistencia_fecha:
            raise AsistenciaYaGeneradaException()
        
        asignacion_colaborador = self.asignacion_repository.get_by_colaborador_id_and_actual(usuario.colaborador_id)
        
        if not asignacion_colaborador:
            raise AsistenciaSinHorarioHoyException()
        
        horario_detalle = self.horario_detalle_repository.get_by_dia_semana_horario_id(
            asignacion_colaborador.horario_id, datetime.now().weekday()
        )
        
        if not horario_detalle:
            raise AsistenciaSinHorarioHoyException()
        
        nueva_asistencia = Asistencia(
            colaborador_id=usuario.colaborador_id,
            fecha=fecha_actual,
        )
        
        return self.asistencia_repository.create(nueva_asistencia)
    

    def marcar_asistencia(self, asistencia):
        self._load_static_data()

        dia_hoy = datetime.now().weekday()

        asignacion_colaborador = self.asignacion_repository.get_by_colaborador_id_and_actual(
            asistencia.colaborador_id
        )

        if not asignacion_colaborador:
            raise AsistenciaSinHorarioHoyException()

        horario_detalle = self.horario_detalle_repository.get_by_dia_semana_horario_id(
            asignacion_colaborador.horario_id, dia_hoy
        )

        if not horario_detalle:
            raise AsistenciaSinHorarioHoyException()

        # obtenemos la asistencia ya creada de hoy
        asistencia_hoy = self.asistencia_repository.get_by_colaborador_id_and_fecha(
            asistencia.colaborador_id, asistencia.fecha
        )

        if not asistencia_hoy:
            raise AsistenciaNoGeneradoException()

        if asistencia_hoy.estado_asistencia_id == self._falta_estado_asistencia.id:
            raise AsistenciaFaltaException()
        
        if asistencia_hoy.hora_entrada != None and asistencia_hoy.hora_salida != None:
            raise AsistenciaMarcadaException()
                
        # si el horario existe entonces tenemos que preguntar si ya marco asistencia
        existe_marcacion = (
            self.marcacion_repository.get_ultima_marcacion_hoy_by_colaborador_id(
                asistencia.colaborador_id
            )
        )

        hora_marcado = datetime.now()

        entrada = self._entrada_tipo_marcacion
        salida = self._salida_tipo_marcacion
        temprano = self._temprano_estado_asistencia
        tarde = self._tarde_estado_asistencia
        puntual = self._puntual_estado_asistencia

        if not existe_marcacion:
            nueva_marcacion = Marcacion(
                hora_marcado=hora_marcado,
                colaborador_id=asistencia.colaborador_id,
                tipo_marcacion_id=entrada.id,
                asistencia_id=asistencia_hoy.id
            )
            self.marcacion_repository.create(nueva_marcacion)

            asistencia_hoy.hora_entrada = hora_marcado.time()

            attendance_date = asistencia.fecha
            hora_inicio_programada_dt = datetime.combine(
                attendance_date, horario_detalle.hora_inicio
            )
            hora_tolerancia_entrada_dt = hora_inicio_programada_dt + timedelta(
                minutes=horario_detalle.tolerancia_minutos
            )
            hora_marcado_entrada_dt = datetime.combine(
                attendance_date, asistencia_hoy.hora_entrada
            )

            # Validamos si hay tardanza
            if hora_marcado_entrada_dt > hora_tolerancia_entrada_dt:
                minutos_tarde = calcular_tardanza(
                    hora_esperada=horario_detalle.hora_inicio,
                    tolerancia=horario_detalle.tolerancia_minutos,
                    hora_marcacion=asistencia_hoy.hora_entrada,
                )

                tardanza = Tardanza(
                    colaborador_id=asistencia.colaborador_id,
                    marcacion_id=nueva_marcacion.id,
                    fecha_sucedido=hora_marcado.date(),
                    minutos=minutos_tarde,
                    justificada=False,
                )
                self.tardanza_repository.create(tardanza)

                asistencia_hoy.estado_asistencia_id = tarde.id
            else:
                asistencia_hoy.estado_asistencia_id = puntual.id
        else:
            nueva_marcacion = Marcacion(
                hora_marcado=hora_marcado,
                colaborador_id=asistencia.colaborador_id,
                tipo_marcacion_id=salida.id,
                asistencia_id=asistencia_hoy.id
            )
            self.marcacion_repository.create(nueva_marcacion)

            # Asignamos la hora de marcado a la hora de salida
            asistencia_hoy.hora_salida = hora_marcado.time()
            
            attendance_date = asistencia_hoy.fecha

            hora_salida_programada_dt = datetime.combine(
                attendance_date, horario_detalle.hora_salida
            )
            hora_tolerancia_salida_dt = hora_salida_programada_dt - timedelta(
                minutes=horario_detalle.tolerancia_minutos
            )
            hora_marcado_salida_dt = datetime.combine(
                attendance_date, asistencia_hoy.hora_salida
            )

            if hora_marcado_salida_dt < hora_tolerancia_salida_dt:
                asistencia_hoy.estado_asistencia_id = temprano.id
            else:
                asistencia_hoy.estado_asistencia_id = puntual.id

        return self.asistencia_repository.update(asistencia_hoy.id, asistencia_hoy)

    def marcar_falta(self, asistencia):
        self._load_static_data()

        dia_hoy = datetime.now().weekday()

        asignacion_colaborador = self.asignacion_repository.get_by_colaborador_id_and_actual(
            asistencia.colaborador_id
        )

        if not asignacion_colaborador:
            raise AsistenciaSinHorarioHoyException()

        horario_detalle = self.horario_detalle_repository.get_by_dia_semana_horario_id(
            asignacion_colaborador.horario_id, dia_hoy
        )

        if not horario_detalle:
            raise AsistenciaSinHorarioHoyException()

        # obtenemos la asistencia ya creada de hoy
        asistencia_hoy = self.asistencia_repository.get_by_colaborador_id_and_fecha(
            asistencia.colaborador_id, asistencia.fecha
        )

        if not asistencia_hoy:
            raise AsistenciaNoGeneradoException()

        # si el horario existe entonces tenemos que preguntar si ya marco asistencia
        existe_marcacion = (
            self.marcacion_repository.get_ultima_marcacion_hoy_by_colaborador_id(
                asistencia.colaborador_id
            )
        )

        falta = self._falta_estado_asistencia

        # si existe marcacion entonces no podemos marcar falta
        if existe_marcacion:
            raise AsistenciaMarcadaException()

        asistencia_hoy.estado_asistencia_id = falta.id
        return self.asistencia_repository.update(asistencia_hoy.id, asistencia_hoy)

    def get_all_asistencias(self):
        return self.asistencia_repository.get_all()

    def get_all_filters_asistencias(self, limit=100, offset=0, order_by="creado_en"):
        asistencias, page = self.asistencia_repository.get_all_filters(
            limit, offset, order_by
        )
        total = self.asistencia_repository.count_all_filters()
        total_page = max(1, (total + limit - 1) // limit)
        return asistencias, page, total_page

    def get_asistencia_by_id(self, asistencia_id):
        asistencia = self.asistencia_repository.get_by_id(asistencia_id)
        return asistencia

    def update_asistencia(self, asistencia_id, asistencia):
        self._load_static_data()

        asistencia_old = self.get_asistencia_by_id(asistencia_id)
        
        if asistencia_old.estado_asistencia_id == self._falta_estado_asistencia.id:
            raise AsistenciaFaltaException()
        
        if asistencia_old.hora_entrada != None and asistencia_old.hora_salida != None:
            raise AsistenciaMarcadaException()
        
        if asistencia.hora_entrada != None:
            self.marcacion_repository.create(
                Marcacion(
                    hora_marcado=asistencia.hora_entrada,
                    colaborador_id=asistencia.colaborador_id,
                    tipo_marcacion_id=self._entrada_tipo_marcacion.id,
                    asistencia_id=asistencia_id
                )
            )
            
        if asistencia.hora_salida != None:
            self.marcacion_repository.create(
                Marcacion(
                    hora_marcado=asistencia.hora_salida,
                    colaborador_id=asistencia.colaborador_id,
                    tipo_marcacion_id=self._salida_tipo_marcacion.id,
                    asistencia_id=asistencia_id
                )
            )
        
        if asistencia.hora_entrada != None and asistencia.hora_salida != None:
            asistencia.estado_asistencia_id = self._puntual_estado_asistencia.id
        elif asistencia.hora_entrada != None:
            asistencia.estado_asistencia_id = self._tarde_estado_asistencia.id
        elif asistencia.hora_salida != None:
            asistencia.estado_asistencia_id = self._temprano_estado_asistencia.id
        
        return self.asistencia_repository.update(asistencia_id, asistencia)

    def change_asistencia_status(self, asistencia_id):
        return self.asistencia_repository.change_status(asistencia_id)
