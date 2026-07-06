from tests.modules.core._helpers import crear_ciudad, crear_departamento, crear_pais


def test_create_ubicacion(client):
    pais = crear_pais(client)
    departamento = crear_departamento(client, pais["id"])
    ciudad = crear_ciudad(client, departamento["id"])
    response = client.post(
        "/ubicaciones/",
        json={"direccion": "Av. Arequipa 123", "ciudad_id": ciudad["id"]},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["direccion"] == "Av. Arequipa 123"
    assert body["ciudad_id"] == ciudad["id"]
    assert "id" in body
