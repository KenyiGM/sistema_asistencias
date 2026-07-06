from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from datetime import datetime, timezone, time


class HorarioDetalle(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)

    horario_id: UUID = Field(nullable=False, foreign_key="horario.id")
    hora_inicio: time = Field(nullable=False)
    hora_fin: time = Field(nullable=False)
    dia_semana: int = Field(nullable=False, ge=1, le=7)
    tolerancia_minutos: int = Field(nullable=False, ge=0, default=0)
    cantidad_horas: int = Field(nullable=False, ge=0, default=0)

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
    horario: "Horario" = Relationship(back_populates="horario_detalles")  # type: ignore
