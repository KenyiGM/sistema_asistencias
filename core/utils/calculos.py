from datetime import datetime, timedelta


def calcular_tardanza(
    hora_esperada: datetime, tolerancia: int, hora_marcacion: datetime
) -> timedelta:
    diferencia = hora_marcacion - hora_esperada
    return max(diferencia - timedelta(minutes=tolerancia), timedelta(0))


def calcular_horas_trabajadas(hora_inicio, hora_fin) -> float:
    hora_inicio_dt = hora_inicio.strftime("%H:%M")
    hora_fin_dt = hora_fin.strftime("%H:%M")

    diferencia = datetime.strptime(hora_fin_dt, "%H:%M") - datetime.strptime(
        hora_inicio_dt, "%H:%M"
    )

    return diferencia.total_seconds() / 3600
