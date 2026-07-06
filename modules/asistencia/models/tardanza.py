from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from datetime import datetime, timezone, date


class Tardanza(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)

    colaborador_id: UUID = Field(nullable=False, foreign_key="colaborador.id")
    marcacion_id: UUID = Field(nullable=False, foreign_key="marcacion.id")
    fecha_sucedido: date = Field(nullable=False)
    minutos: int = Field(default=0, nullable=False, ge=0)

    justificada: bool = Field(default=False, nullable=False)
    observacion: str = Field(nullable=True, max_length=255)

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
    colaborador: "Colaborador" = Relationship(back_populates="tardanzas")  # type: ignore
    marcacion: "Marcacion" = Relationship(back_populates="tardanzas")  # type: ignore

    asistencias: list["Asistencia"] = Relationship(back_populates="tardanza")  # type: ignore
