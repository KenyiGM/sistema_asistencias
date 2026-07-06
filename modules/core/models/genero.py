from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from sqlalchemy import Column, String
from datetime import datetime, timezone


class Genero(SQLModel, table=True):
    id: UUID = Field(
        default_factory=uuid4, primary_key=True, index=True, nullable=False
    )
    nombre: str = Field(index=True, nullable=False, min_length=3, max_length=50)
    codigo: str = Field(
        min_length=2,
        max_length=20,
        sa_column=Column(
            String(20, collation="NOCASE"), unique=True, index=True, nullable=False
        ),
    )
    descripcion: str | None = Field(default=None, nullable=True, max_length=255)
    activo: bool = Field(default=True, index=True)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    colaboradores: list["Colaborador"] = Relationship(back_populates="genero")  # type: ignore
