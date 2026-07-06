from databases.database import engine
from sqlmodel import Session, select
from datetime import date, time, datetime, timezone
from pwdlib import PasswordHash

from modules.organizacion.models.empresa import Empresa
from modules.organizacion.models.sede import Sede
from modules.organizacion.models.area import Area
from modules.organizacion.models.cargo import Cargo
from modules.core.models.pais import Pais
from modules.core.models.genero import Genero
from modules.core.models.estado_civil import EstadoCivil
from modules.core.models.ubicacion import Ubicacion
from modules.core.models.colaborador import Colaborador
from modules.seguridad.models.rol import Rol
from modules.seguridad.models.usuario import Usuario
from modules.horario.models.horario import Horario
from modules.horario.models.horario_detalle import HorarioDetalle
from modules.horario.models.asignacion import Asignacion


def generar_datos_prueba():
    with Session(engine) as session:
        # 1. Verificar si ya existe el usuario admin de prueba
        admin_usuario = session.exec(select(Usuario).where(Usuario.username == "admin")).first()
        if admin_usuario:
            return

        # 2. Obtener datos base de los seeds existentes
        pais = session.exec(select(Pais).where(Pais.codigo == "PE")).first()
        if not pais:
            pais = Pais(nombre="Perú", codigo="PE")
            session.add(pais)
            session.commit()
            session.refresh(pais)

        ubicacion = session.exec(select(Ubicacion)).first()
        if not ubicacion:
            # Si no hay ubicacion, la creamos (debería existir por los core seeds)
            from modules.core.models.ciudad import Ciudad
            ciudad = session.exec(select(Ciudad)).first()
            if not ciudad:
                from modules.core.models.departamento import Departamento
                departamento = session.exec(select(Departamento)).first()
                if not departamento:
                    departamento = Departamento(nombre="Lima", codigo="LIM", pais_id=pais.id)
                    session.add(departamento)
                    session.commit()
                    session.refresh(departamento)
                
                ciudad = Ciudad(nombre="Lima", codigo_postal="15044", departamento_id=departamento.id)
                session.add(ciudad)
                session.commit()
                session.refresh(ciudad)
            
            ubicacion = Ubicacion(direccion="Av. Arequipa 123", ciudad_id=ciudad.id)
            session.add(ubicacion)
            session.commit()
            session.refresh(ubicacion)

        genero = session.exec(select(Genero)).first()
        if not genero:
            genero = Genero(nombre="Masculino", codigo="MASCULINO", descripcion="Género masculino")
            session.add(genero)
            session.commit()
            session.refresh(genero)

        estado_civil = session.exec(select(EstadoCivil)).first()
        if not estado_civil:
            estado_civil = EstadoCivil(nombre="Soltero(a)", codigo="SOL")
            session.add(estado_civil)
            session.commit()
            session.refresh(estado_civil)

        rol_admin = session.exec(select(Rol).where(Rol.codigo == "ADMINISTRADOR")).first()
        if not rol_admin:
            rol_admin = Rol(nombre="Administrador", codigo="ADMINISTRADOR", descripcion="Tiene el control completo del sistema")
            session.add(rol_admin)
            session.commit()
            session.refresh(rol_admin)

        # 3. Crear Estructura Organizacional
        empresa = session.exec(select(Empresa).where(Empresa.ruc == "20123456789")).first()
        if not empresa:
            empresa = Empresa(nombre="Empresa Demo S.A.C.", ruc="20123456789")
            session.add(empresa)
            session.commit()
            session.refresh(empresa)

        sede = session.exec(select(Sede).where(Sede.nombre == "Sede Central", Sede.empresa_id == empresa.id)).first()
        if not sede:
            sede = Sede(nombre="Sede Central", empresa_id=empresa.id, ubicacion_id=ubicacion.id)
            session.add(sede)
            session.commit()
            session.refresh(sede)

        area = session.exec(select(Area).where(Area.nombre == "Tecnología de la Información", Area.sede_id == sede.id)).first()
        if not area:
            area = Area(nombre="Tecnología de la Información", sede_id=sede.id)
            session.add(area)
            session.commit()
            session.refresh(area)

        cargo = session.exec(select(Cargo).where(Cargo.nombre == "Administrador de Sistemas", Cargo.area_id == area.id)).first()
        if not cargo:
            cargo = Cargo(nombre="Administrador de Sistemas", area_id=area.id)
            session.add(cargo)
            session.commit()
            session.refresh(cargo)

        # 4. Crear Colaborador de Prueba
        colaborador = session.exec(select(Colaborador).where(Colaborador.correo == "admin@sistema.com")).first()
        if not colaborador:
            colaborador = Colaborador(
                codigo="COLAB-001",
                nombre="Administrador",
                apellido="Del Sistema",
                fecha_nacimiento=date(1990, 1, 1),
                correo="admin@sistema.com",
                telefono="999888777",
                dni="77777777",
                cargo_id=cargo.id,
                genero_id=genero.id,
                estado_civil_id=estado_civil.id,
                lugar_nacimiento_id=ubicacion.id,
            )
            session.add(colaborador)
            session.commit()
            session.refresh(colaborador)

        # 5. Crear Usuario Administrador de Prueba
        password_hashed = PasswordHash.recommended().hash("admin123")
        admin_usuario = Usuario(
            username="admin",
            password_hashed=password_hashed,
            colaborador_id=colaborador.id,
            rol_id=rol_admin.id,
        )
        session.add(admin_usuario)
        session.commit()

        # 6. Crear Horario
        horario = session.exec(select(Horario).where(Horario.nombre == "Horario Administrativo")).first()
        if not horario:
            horario = Horario(
                nombre="Horario Administrativo",
                descripcion="Horario regular de oficina"
            )
            session.add(horario)
            session.commit()
            session.refresh(horario)

            # Crear detalles para Lunes a Viernes (días 1 al 5)
            for dia in range(1, 6):
                detalle = HorarioDetalle(
                    horario_id=horario.id,
                    hora_inicio=time(9, 0, 0),
                    hora_fin=time(18, 0, 0),
                    dia_semana=dia,
                    tolerancia_minutos=15,
                    cantidad_horas=8
                )
                session.add(detalle)
            session.commit()

        # 7. Asignar Horario al Colaborador
        asignacion = session.exec(select(Asignacion).where(Asignacion.colaborador_id == colaborador.id, Asignacion.horario_id == horario.id)).first()
        if not asignacion:
            asignacion = Asignacion(
                colaborador_id=colaborador.id,
                horario_id=horario.id,
                fecha_inicio=date.today(),
                es_actual=True
            )
            session.add(asignacion)
            session.commit()
