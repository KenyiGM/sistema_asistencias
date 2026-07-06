from uuid import uuid4


def test_create_usuario(client):
    response_rol = client.post(
        "/roles/",
        json={
            "nombre": "Rol Usuario Test",
            "codigo": "RUT",
            "activo": True,
            "descripcion": "Test",
        },
    )
    rol_id = response_rol.json()["id"]

    response = client.post(
        "/usuarios/",
        json={
            "username": "admin2",
            "password": "password123",
            "colaborador_id": str(uuid4()),
            "rol_id": rol_id,
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["username"] == "admin2"
    assert "id" in body
