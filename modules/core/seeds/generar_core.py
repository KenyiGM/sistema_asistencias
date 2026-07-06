from databases.database import engine
from sqlmodel import Session
from sqlalchemy import select

from modules.core.models.pais import Pais
from modules.core.models.departamento import Departamento
from modules.core.models.ciudad import Ciudad
from modules.core.models.ubicacion import Ubicacion
from modules.core.models.genero import Genero
from modules.core.models.estado_civil import EstadoCivil


def generador_core():
    with Session(engine) as session:
        # Generar Pais
        pais = session.exec(select(Pais).where(Pais.codigo == "PE")).first()
        if not pais:
            pais = Pais(nombre="Perú", codigo="PE")
            session.add(pais)
            session.commit()
            session.refresh(pais)

        # Generar Departamento
        departamento = session.exec(
            select(Departamento).where(Departamento.codigo == "LIM")
        ).first()
        if not departamento:
            departamento = Departamento(nombre="Lima", codigo="LIM", pais_id=pais.id)
            session.add(departamento)
            session.commit()
            session.refresh(departamento)

        # Generar Ciudad
        ciudad = session.exec(
            select(Ciudad).where(Ciudad.codigo_postal == "15044")
        ).first()
        if not ciudad:
            ciudad = Ciudad(
                nombre="Lima", codigo_postal="15044", departamento_id=departamento.id
            )
            session.add(ciudad)
            session.commit()
            session.refresh(ciudad)

        # Generar Ubicacion
        ubicacion = session.exec(
            select(Ubicacion).where(Ubicacion.direccion == "Av. Arequipa 123")
        ).first()
        if not ubicacion:
            ubicacion = Ubicacion(
                direccion="Av. Arequipa 123",
                ciudad_id=ciudad.id,
            )
            session.add(ubicacion)
            session.commit()
            session.refresh(ubicacion)

        # Generar Generos
        generos = [
            {
                "nombre": "Masculino",
                "codigo": "MACULINO",
                "descripcion": "Género masculino",
            },
            {
                "nombre": "Femenino",
                "codigo": "FEMENINO",
                "descripcion": "Género femenino",
            },
            {"nombre": "Otro", "codigo": "OTRO", "descripcion": "Otro género"},
        ]
        for g in generos:
            gen = session.exec(
                select(Genero).where(Genero.codigo == g["codigo"])
            ).first()
            if not gen:
                session.add(Genero(**g))
        session.commit()

        # Generar Estado Civil
        estados_civiles = [
            {"nombre": "Soltero(a)", "codigo": "SOL"},
            {"nombre": "Casado(a)", "codigo": "CAS"},
            {"nombre": "Divorciado(a)", "codigo": "DIV"},
            {"nombre": "Viudo(a)", "codigo": "VIU"},
        ]
        for ec in estados_civiles:
            estado = session.exec(
                select(EstadoCivil).where(EstadoCivil.codigo == ec["codigo"])
            ).first()
            if not estado:
                session.add(EstadoCivil(**ec))
        session.commit()
