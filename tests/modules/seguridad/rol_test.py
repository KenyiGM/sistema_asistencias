

def test_create_rol(client):
    response = client.post(
        "/roles/",
        json={
            "nombre": "Nuevo Rol",
            "codigo": "NUEVO_ROL",
            "activo": True,
            "descripcion": "Un rol nuevo",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["nombre"] == "Nuevo Rol"
    assert body["codigo"] == "NUEVO_ROL"
    assert "id" in body
