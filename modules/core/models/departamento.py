from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from sqlalchemy import Column, String
from datetime import datetime, timezone


class Departamento(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre: str = Field(nullable=False, index=True, min_length=3)
    codigo: str = Field(
        min_length=3,
        sa_column=Column(
            String(collation="NOCASE"), unique=True, index=True, nullable=False
        ),
    )
    pais_id: UUID = Field(nullable=False, index=True, foreign_key="pais.id")
    activo: bool = Field(default=True, nullable=False)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    pais: "Pais" = Relationship(back_populates="departamentos")  # type: ignore

    ciudades: list["Ciudad"] = Relationship(back_populates="departamento")  # type: ignore
