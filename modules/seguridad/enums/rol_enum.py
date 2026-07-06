from enum import Enum


class RolEnum(Enum):
    ADMINISTRADOR = "Tiene el control completo del sistema"
    SUPERVISOR = "Tiene el control de la asistencia de los colaboradores"
    COLABORADOR = "Tiene el control de sus propios datos"
