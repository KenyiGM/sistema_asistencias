def test_create_pais(client):
    response = client.post(
        "/paises/",
        json={"nombre": "Peru", "codigo": "PE", "activo": True},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["nombre"] == "Peru"
    assert body["codigo"] == "PE"
    assert body["activo"] is True
    assert "id" in body
