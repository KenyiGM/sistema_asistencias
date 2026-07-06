from tests.modules.core._helpers import crear_pais


def test_create_departamento(client):
    pais = crear_pais(client)
    response = client.post(
        "/departamentos/",
        json={
            "nombre": "Lima",
            "codigo": "LIM",
            "pais_id": pais["id"],
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["nombre"] == "Lima"
    assert body["codigo"] == "LIM"
    assert body["pais_id"] == pais["id"]
    assert "id" in body
