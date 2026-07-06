from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from datetime import datetime, timezone


class Ubicacion(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    direccion: str = Field(nullable=False, index=True, min_length=5, max_length=100)
    ciudad_id: UUID = Field(nullable=False, index=True, foreign_key="ciudad.id")
    activo: bool = Field(default=True, index=True)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    ciudad: "Ciudad" = Relationship(back_populates="ubicaciones")  # type: ignore

    colaboradores: list["Colaborador"] = Relationship(back_populates="lugar_nacimiento")  # type: ignore
    sedes: list["Sede"] = Relationship(back_populates="ubicacion")  # type: ignore
