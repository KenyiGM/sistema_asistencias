from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from sqlalchemy import Column, String
from datetime import datetime, timezone


class Rol(SQLModel, table=True):
    id: UUID = Field(
        default_factory=uuid4, primary_key=True, index=True, nullable=False
    )
    nombre: str = Field(nullable=False, index=True, min_length=3, max_length=50)
    codigo: str = Field(
        min_length=3,
        max_length=50,
        sa_column=Column(
            String(50, collation="NOCASE"), unique=True, index=True, nullable=False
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

    usuarios: list["Usuario"] = Relationship(back_populates="rol")  # type: ignore
