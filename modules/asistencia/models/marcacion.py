from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from datetime import datetime, timezone


class Marcacion(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)

    hora_marcado: datetime = Field(nullable=False)
    colaborador_id: UUID = Field(nullable=False, foreign_key="colaborador.id")
    tipo_marcacion_id: UUID = Field(nullable=False, foreign_key="tipo_marcacion.id")
    asistencia_id: UUID = Field(nullable=False, foreign_key="asistencia.id")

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
    tipo_marcacion: "TipoMarcacion" = Relationship(back_populates="marcaciones")  # type: ignore
    colaborador: "Colaborador" = Relationship(back_populates="marcaciones")  # type: ignore
    asistencia: "Asistencia" = Relationship(back_populates="marcaciones")  # type: ignore

    tardanzas: list["Tardanza"] = Relationship(back_populates="marcacion")  # type: ignore
