from enum import Enum


class TipoMarcacionEnum(str, Enum):
    INGRESO = "Es el ingreso del colaborador"
    SALIDA = "Es la salida del colaborador"
