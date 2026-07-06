import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel, Session, create_engine

from databases.database import get_session
from main import app

# Importa los modelos para registrar todas las tablas en SQLModel.metadata.
import modules.core.models.ciudad  # noqa: F401
import modules.core.models.colaborador  # noqa: F401
import modules.core.models.departamento  # noqa: F401
import modules.core.models.estado_civil  # noqa: F401
import modules.core.models.genero  # noqa: F401
import modules.core.models.pais  # noqa: F401
import modules.core.models.ubicacion  # noqa: F401
import modules.organizacion.models.area  # noqa: F401
import modules.organizacion.models.cargo  # noqa: F401
import modules.organizacion.models.empresa  # noqa: F401
import modules.organizacion.models.sede  # noqa: F401
import modules.seguridad.models.rol  # noqa: F401
import modules.seguridad.models.usuario  # noqa: F401

@pytest.fixture
def test_engine():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    return engine


@pytest.fixture
def client(test_engine):
    from core.depends.rol_depend import get_current_user
    from modules.seguridad.models.usuario import Usuario
    from modules.seguridad.models.rol import Rol

    def override_get_session():
        with Session(test_engine) as session:
            yield session

    def override_get_current_user():
        return Usuario(
            correo="admin@ejemplo.com",
            contrasena_hash="fakehash",
            activo=True,
            rol=Rol(nombre="Administrador", codigo="ADMINISTRADOR", activo=True)
        )

    app.dependency_overrides[get_session] = override_get_session
    app.dependency_overrides[get_current_user] = override_get_current_user
    
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
