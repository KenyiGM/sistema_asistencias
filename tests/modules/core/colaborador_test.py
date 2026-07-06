from uuid import uuid4


def test_create_colaborador(client):
    response = client.post(
        "/colaboradores/",
        json={
            "codigo": "COL-001",
            "nombre": "Juan",
            "apellido": "Perez",
            "fecha_nacimiento": "1990-01-01",
            "correo": "ejemplo@ejemplo.com",
            "telefono": "987654321",
            "dni": "12345678",
            "cargo_id": str(uuid4()),
            "genero_id": str(uuid4()),
            "estado_civil_id": str(uuid4()),
            "lugar_nacimiento_id": str(uuid4()),
        },
    )

    assert response.status_code == 200
