from sqlmodel import Field, Relationship, SQLModel
from uuid import UUID, uuid4
from sqlalchemy import Column, String
from datetime import datetime, timezone


class Empresa(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre: str = Field(nullable=False, index=True, min_length=3)
    ruc: str = Field(
        min_length=11,
        sa_column=Column(
            String(11, collation="NOCASE"), unique=True, index=True, nullable=False
        ),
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

    sedes: list["Sede"] = Relationship(back_populates="empresa")  # type: ignore
