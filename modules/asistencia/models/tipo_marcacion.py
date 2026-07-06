from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from datetime import datetime, timezone


class TipoMarcacion(SQLModel, table=True):
    __tablename__ = "tipo_marcacion"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre: str = Field(nullable=False, index=True, min_length=3, max_length=50)
    descripcion: str = Field(nullable=True, max_length=255)
    activo: bool = Field(default=True, nullable=False)
    creado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    actualizado_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )

    # relationships
    marcaciones: list["Marcacion"] = Relationship(back_populates="tipo_marcacion")  # type: ignore
