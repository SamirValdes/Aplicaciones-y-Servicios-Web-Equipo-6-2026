"""Módulo que define el modelo de base de datos para mascota"""

from uuid import UUID, uuid4

from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.database.database import Base


# pylint: disable=too-few-public-methods
class Mascota(Base):
    """Clase que representa la entidad de mascota en la base de datos"""

    __tablename__  = "mascotas"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    especie: Mapped[str] = mapped_column(String(50), nullable=False)
    edad: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    adoptada: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    