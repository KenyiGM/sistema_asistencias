from modules.asistencia.seeds.generar_estado_asistencia import (
    generador_estado_asistencia,
)
from modules.asistencia.seeds.generar_tipo_marcacion import generador_tipo_marcacion


def asistencia_generar_seeds():
    generador_estado_asistencia()
    generador_tipo_marcacion()
