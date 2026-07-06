from datetime import date


def verificar_order_by(order_by: str):
    campos_validos = ["creado_en", "actualizado_en"]
    if order_by not in campos_validos:
        raise ValueError(
            f"El campo 'order_by' debe ser uno de los siguientes: {', '.join(campos_validos)}"
        )
    return order_by


def verificar_fechas_validas(fecha_inicio: date, fecha_fin: date):
    return fecha_inicio < fecha_fin
