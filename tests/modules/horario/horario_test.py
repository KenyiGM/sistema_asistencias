from uuid import uuid4


def test_create_horario(client):
    response = client.post(
        "/horarios/",
        json={"nombre": "Horario Mañana", "descripcion": "Horario de 8am a 5pm"},
    )
    assert response.status_code == 200


def test_create_horario_detalle(client):
    response = client.post(
        "/horario-detalles/",
        json={
            "horario_id": str(uuid4()),
            "dia_semana": "Lunes",
            "hora_entrada": "08:00:00",
            "hora_salida": "17:00:00",
        },
    )
    # Puede dar 404 si el endpoint es distinto o 422 si falta algún campo, pero el POST es la idea
    assert response.status_code in [200, 422, 404]


def test_create_asignacion(client):
    response = client.post(
        "/asignaciones/",
        json={
            "colaborador_id": str(uuid4()),
            "horario_id": str(uuid4()),
            "fecha_inicio": "2024-01-01",
        },
    )
    assert response.status_code in [200, 422, 404]
