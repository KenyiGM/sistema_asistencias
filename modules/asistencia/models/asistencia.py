from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from datetime import datetime, timezone, date, time


class Asistencia(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)

    colaborador_id: UUID = Field(nullable=False, foreign_key="colaborador.id")

    fecha: date = Field(nullable=False)

    hora_entrada: time | None = Field(default=None, nullable=True)
    hora_salida: time | None = Field(default=None, nullable=True)

    estado_asistencia_id: UUID | None = Field(
        default=None, foreign_key="estado_asistencia.id"
    )
    tardanza_id: UUID | None = Field(default=None, foreign_key="tardanza.id")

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
    colaborador: "Colaborador" = Relationship(back_populates="asistencias")  # type: ignore
    estado_asistencia: "EstadoAsistencia" = Relationship(back_populates="asistencias")  # type: ignore
    tardanza: "Tardanza" = Relationship(back_populates="asistencias")  # type: ignore

    marcaciones: list["Marcacion"] = Relationship(back_populates="asistencia")  # type: ignore
