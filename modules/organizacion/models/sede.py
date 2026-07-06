from sqlmodel import Field, Relationship, SQLModel
from datetime import datetime, timezone
from uuid import UUID, uuid4


class Sede(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre: str = Field(nullable=False, index=True, min_length=3)

    empresa_id: UUID = Field(nullable=False, index=True, foreign_key="empresa.id")
    ubicacion_id: UUID = Field(nullable=False, index=True, foreign_key="ubicacion.id")

    activo: bool = Field(default=True, index=True)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    empresa: "Empresa" = Relationship(back_populates="sedes")  # type: ignore
    ubicacion: "Ubicacion" = Relationship(back_populates="sedes")  # type: ignore

    areas: list["Area"] = Relationship(back_populates="sede")  # type: ignore
