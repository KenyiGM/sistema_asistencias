from enum import Enum


class EstadoAsistenciaEnum(Enum):
    TEMPRANO = "Salida antes del horario establecido"
    PUNTUAL = "Ingreso en el horario establecido"
    TARDE = "Llegada posterior al horario establecido"
    FALTA = "No se registro asistencia"
    JUSTIFICADO = "Asistencia justificada"
