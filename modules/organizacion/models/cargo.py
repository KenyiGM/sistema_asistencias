from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from datetime import datetime, timezone


class Cargo(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre: str = Field(nullable=False, index=True, min_length=3)
    area_id: UUID = Field(nullable=False, index=True, foreign_key="area.id")

    activo: bool = Field(default=True, index=True)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    area: "Area" = Relationship(back_populates="cargos")  # type: ignore

    colaboradores: list["Colaborador"] = Relationship(back_populates="cargo")  # type: ignore
