from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from datetime import date, datetime, timezone
from pydantic import EmailStr
from sqlalchemy import Column, String


class Colaborador(SQLModel, table=True):
    id: UUID = Field(
        default_factory=uuid4, primary_key=True, index=True, nullable=False
    )
    codigo: str = Field(
        sa_column=Column(
            String(collation="NOCASE"), unique=True, index=True, nullable=False
        )
    )

    nombre: str = Field(index=True, nullable=False, min_length=3, max_length=100)
    apellido: str = Field(index=True, nullable=False, min_length=3, max_length=100)
    fecha_nacimiento: date = Field(nullable=False, index=True)
    correo: EmailStr = Field(
        min_length=5,
        max_length=100,
        sa_column=Column(
            String(100, collation="NOCASE"), unique=True, index=True, nullable=False
        ),
    )
    telefono: str | None = Field(
        default=None, nullable=True, index=True, min_length=6, max_length=20
    )
    dni: str = Field(
        min_length=7,
        max_length=20,
        sa_column=Column(
            String(20, collation="NOCASE"), unique=True, index=True, nullable=False
        ),
    )

    cargo_id: UUID = Field(nullable=False, index=True, foreign_key="cargo.id")
    genero_id: UUID = Field(nullable=False, index=True, foreign_key="genero.id")
    estado_civil_id: UUID = Field(
        nullable=False, index=True, foreign_key="estado_civil.id"
    )
    lugar_nacimiento_id: UUID = Field(
        nullable=False, index=True, foreign_key="ubicacion.id"
    )

    activo: bool = Field(default=True, index=True)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )
    creado_por: UUID | None = Field(default=None, nullable=True)
    actualizado_por: UUID | None = Field(default=None, nullable=True)

    cargo: "Cargo" = Relationship(back_populates="colaboradores")  # type: ignore
    genero: "Genero" = Relationship(back_populates="colaboradores")  # type: ignore
    estado_civil: "EstadoCivil" = Relationship(back_populates="colaboradores")  # type: ignore
    lugar_nacimiento: "Ubicacion" = Relationship(back_populates="colaboradores")  # type: ignore

    usuarios: list["Usuario"] = Relationship(back_populates="colaborador")  # type: ignore
    marcaciones: list["Marcacion"] = Relationship(back_populates="colaborador")  # type: ignore
    asignaciones: list["Asignacion"] = Relationship(back_populates="colaborador")  # type: ignore

    asistencias: list["Asistencia"] = Relationship(back_populates="colaborador")  # type: ignore
    tardanzas: list["Tardanza"] = Relationship(back_populates="colaborador")  # type: ignore
