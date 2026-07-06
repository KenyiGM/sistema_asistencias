def test_create_genero(client):
    response = client.post(
        "/generos/",
        json={
            "nombre": "Masculino",
            "codigo": "MA",
            "descripcion": "Genero masculino",
            "activo": True,
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["nombre"] == "Masculino"
    assert body["codigo"] == "MA"
    assert body["descripcion"] == "Genero masculino"
    assert body["activo"] is True
    assert "id" in body
