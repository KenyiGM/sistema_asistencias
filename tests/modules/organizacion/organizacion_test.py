from uuid import uuid4


def test_create_empresa(client):
    response = client.post(
        "/empresas/", json={"nombre": "Mi Empresa", "ruc": "12345678901"}
    )
    assert response.status_code == 200
    body = response.json()
    assert body["nombre"] == "Mi Empresa"
    assert "id" in body


def test_create_sede(client):
    response = client.post(
        "/sedes/",
        json={
            "nombre": "Sede Principal",
            "empresa_id": str(uuid4()),
            "ubicacion_id": str(uuid4()),
        },
    )
    assert response.status_code == 200


def test_create_area(client):
    response = client.post(
        "/areas/",
        json={"nombre": "Recursos Humanos", "codigo": "RRHH", "sede_id": str(uuid4())},
    )
    assert response.status_code == 200


def test_create_cargo(client):
    response = client.post(
        "/cargos/", json={"nombre": "Gerente", "codigo": "GER", "area_id": str(uuid4())}
    )
    assert response.status_code == 200
