from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from datetime import datetime, timezone, date


class Asignacion(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)

    colaborador_id: UUID = Field(nullable=False, foreign_key="colaborador.id")
    horario_id: UUID = Field(nullable=False, foreign_key="horario.id")

    fecha_inicio: date = Field(nullable=False)
    fecha_fin: date = Field(nullable=True)
    
    es_actual: bool = Field(default=True, nullable=False)
    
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
    colaborador: "Colaborador" = Relationship(back_populates="asignaciones")  # type: ignore
    horario: "Horario" = Relationship(back_populates="asignaciones")  # type: ignore
