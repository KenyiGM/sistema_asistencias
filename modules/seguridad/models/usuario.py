from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from sqlalchemy import Column, String
from datetime import datetime, timezone


class Usuario(SQLModel, table=True):
    id: UUID = Field(
        default_factory=uuid4, primary_key=True, index=True, nullable=False
    )

    username: str = Field(
        min_length=3,
        max_length=50,
        sa_column=Column(
            String(50, collation="NOCASE"), unique=True, index=True, nullable=False
        ),
    )
    password_hashed: str = Field(nullable=False, max_length=255)

    colaborador_id: UUID = Field(
        nullable=False, index=True, foreign_key="colaborador.id"
    )
    rol_id: UUID = Field(nullable=False, index=True, foreign_key="rol.id")

    activo: bool = Field(default=True, index=True)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    colaborador: "Colaborador" = Relationship(back_populates="usuarios")  # type: ignore
    rol: "Rol" = Relationship(back_populates="usuarios")  # type: ignore
