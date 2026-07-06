def crear_pais(client, nombre="Peru", codigo="PE"):
    response = client.post(
        "/paises/",
        json={"nombre": nombre, "codigo": codigo, "activo": True},
    )
    assert response.status_code == 200
    return response.json()


def crear_genero(client, nombre="Masculino", codigo="MA"):
    response = client.post(
        "/generos/",
        json={
            "nombre": nombre,
            "codigo": codigo,
            "descripcion": "Genero masculino",
            "activo": True,
        },
    )
    assert response.status_code == 200
    return response.json()


def crear_estado_civil(client, nombre="Soltero", codigo="SOLTERO"):
    response = client.post(
        "/estados-civiles/",
        json={"nombre": nombre, "codigo": codigo, "activo": True},
    )
    assert response.status_code == 200
    return response.json()


def crear_departamento(client, pais_id, nombre="Lima", codigo="LIM"):
    response = client.post(
        "/departamentos/",
        json={"nombre": nombre, "codigo": codigo, "pais_id": pais_id},
    )
    assert response.status_code == 200
    return response.json()


def crear_ciudad(client, departamento_id, nombre="Miraflores", codigo_postal="15074"):
    response = client.post(
        "/ciudades/",
        json={
            "nombre": nombre,
            "codigo_postal": codigo_postal,
            "departamento_id": departamento_id,
        },
    )
    assert response.status_code == 200
    return response.json()


def crear_ubicacion(client, ciudad_id, direccion="Av. Arequipa 123"):
    response = client.post(
        "/ubicaciones/",
        json={"direccion": direccion, "ciudad_id": ciudad_id},
    )
    assert response.status_code == 200
    return response.json()
