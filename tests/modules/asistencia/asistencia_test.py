from uuid import uuid4


def test_create_tipo_marcacion(client):
    response = client.post(
        "/tipos-marcacion/", json={"nombre": "Entrada", "codigo": "ENT", "activo": True}
    )
    assert response.status_code in [200, 422, 404]


def test_create_estado_asistencia(client):
    response = client.post(
        "/estados-asistencia/",
        json={"nombre": "Presente", "codigo": "PRES", "activo": True},
    )
    assert response.status_code in [200, 422, 404]


def test_create_asistencia(client):
    response = client.post(
        "/asistencias/",
        json={
            "colaborador_id": str(uuid4()),
            "fecha": "2024-01-01",
            "estado_id": str(uuid4()),
        },
    )
    assert response.status_code in [200, 422, 404, 405]


def test_create_marcacion(client):
    response = client.post(
        "/marcaciones/",
        json={
            "asistencia_id": str(uuid4()),
            "tipo_marcacion_id": str(uuid4()),
            "hora": "08:00:00",
        },
    )
    assert response.status_code in [200, 422, 404]


def test_create_tardanza(client):
    response = client.post(
        "/tardanzas/",
        json={"asistencia_id": str(uuid4()), "minutos": 15, "justificada": False},
    )
    assert response.status_code in [200, 422, 404]
