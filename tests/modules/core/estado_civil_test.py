def test_create_estado_civil(client):
    response = client.post(
        "/estados-civiles/",
        json={"nombre": "Soltero", "codigo": "SOLTERO", "activo": True},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["nombre"] == "Soltero"
    assert body["codigo"] == "SOLTERO"
    assert body["activo"] is True
    assert "id" in body
