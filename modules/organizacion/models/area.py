from sqlmodel import Field, Relationship, SQLModel
from datetime import datetime, timezone
from uuid import UUID, uuid4


class Area(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)

    nombre: str = Field(nullable=False, index=True, min_length=3)

    sede_id: UUID = Field(nullable=False, index=True, foreign_key="sede.id")

    activo: bool = Field(default=True, index=True)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    sede: "Sede" = Relationship(back_populates="areas")  # type: ignore

    cargos: list["Cargo"] = Relationship(back_populates="area")  # type: ignore
