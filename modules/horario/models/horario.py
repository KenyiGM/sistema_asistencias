from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from sqlalchemy import Column, String
from datetime import datetime, timezone


class Horario(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre: str = Field(
        min_length=3,
        max_length=50,
        sa_column=Column(
            String(50, collation="NOCASE"), unique=True, index=True, nullable=False
        ),
    )
    descripcion: str = Field(nullable=True, max_length=255)
    activo: bool = Field(default=True, nullable=False)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    horario_detalles: list["HorarioDetalle"] = Relationship(
        back_populates="horario",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )  # type: ignore
    asignaciones: list["Asignacion"] = Relationship(back_populates="horario")  # type: ignore
