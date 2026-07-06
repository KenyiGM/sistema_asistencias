from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from sqlalchemy import Column, String
from datetime import datetime, timezone


class EstadoAsistencia(SQLModel, table=True):
    __tablename__ = "estado_asistencia"

    id: UUID = Field(default_factory=uuid4, primary_key=True)

    nombre: str = Field(
        sa_column=Column(
            String(collation="NOCASE"), unique=True, index=True, nullable=False
        )
    )
    descripcion: str = Field(nullable=True)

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
    asistencias: list["Asistencia"] = Relationship(back_populates="estado_asistencia")  # type: ignore
