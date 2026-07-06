from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from sqlalchemy import Column, String
from datetime import datetime, timezone
from typing import List


class Ciudad(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre: str = Field(nullable=False, index=True, min_length=3)
    codigo_postal: str = Field(
        sa_column=Column(
            String(collation="NOCASE"), unique=True, index=True, nullable=False
        )
    )
    departamento_id: UUID = Field(
        nullable=False, index=True, foreign_key="departamento.id"
    )
    activo: bool = Field(default=True, nullable=False)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    departamento: "Departamento" = Relationship(back_populates="ciudades")  # type: ignore

    ubicaciones: List["Ubicacion"] = Relationship(back_populates="ciudad")  # type: ignore
