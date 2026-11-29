"""Módulo que define los esquemas (schemas) para la mascota"""

# 1. Librerías estándar
from typing import Optional
from uuid import UUID

# 2. Librerías de terceros
from pydantic import BaseModel, Field


class MascotaCreate(BaseModel):
    """Esquema para la creacion de una nueva mascota"""

    nombre: str = Field(min_length=1, max_length=100)
    especie: str = Field(min_length=1, max_length=50)
    # Validamos que la edad sea un número lógico para una mascota
    edad: int = Field(ge=0, le=50)
    adoptada: bool = False


class MascotaUpdate(BaseModel):
    """Esquema para la actualizacion de datos de una mascota"""


    nombre: Optional[str] = Field(default=None, min_length=1, max_length=100)
    especie: Optional[str] = Field(default=None, min_length=1, max_length=50)
    edad: Optional[int] = Field(default=None, ge=0, le=50)
    adoptada: Optional[bool] = None


class MascotaRead(BaseModel):
    """Esquema para la lectura de datos de una mascota"""

    id: UUID
    nombre: str
    especie: str
    edad: int
    adoptada: bool

    model_config = {"from_attributes": True}
    