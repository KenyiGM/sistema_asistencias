from tests.modules.core._helpers import crear_departamento, crear_pais


def test_create_ciudad(client):
    pais = crear_pais(client)
    departamento = crear_departamento(client, pais["id"])
    response = client.post(
        "/ciudades/",
        json={
            "nombre": "Miraflores",
            "codigo_postal": "15074",
            "departamento_id": departamento["id"],
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["nombre"] == "Miraflores"
    assert body["codigo_postal"] == "15074"
    assert body["departamento_id"] == departamento["id"]
    assert "id" in body
