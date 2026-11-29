"""Módulo con las operaciones CRUD para la entidad mascota"""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.entities.mascota import Mascota
from src.schemas.mascota import MascotaCreate, MascotaUpdate


def listar(db: Session) -> list[Mascota]:
    """Obtiene una lista de todas las mascotas ordenadas por nombre"""
    return list(db.scalars(select(Mascota).order_by(Mascota.nombre)))


def obtener_por_id(db: Session, mascota_id: UUID) -> Mascota | None:
    """Busca y retorna una mascota específica por su ID"""
    return db.get(Mascota, mascota_id)


def crear(db: Session, datos: MascotaCreate) -> Mascota:
    """Crea un nuevo registro de mascota en la base de datos"""
    existente = db.scalar(select(Mascota).where(Mascota.nombre == datos.nombre))
    if existente:
        raise ValueError("Ya existe una mascota registrada con ese nombre")

    mascota = Mascota(
        nombre=datos.nombre,
        especie=datos.especie,
        edad=datos.edad,
        adoptada=datos.adoptada,
    )
    db.add(mascota)
    db.commit()
    db.refresh(mascota)
    return mascota


def actualizar(
    db: Session, mascota: Mascota, datos: MascotaUpdate
) -> Mascota:
    """Actualiza los datos de una mascota si se proporcionan nuevos valores"""
    if datos.nombre is not None:
        if datos.nombre != mascota.nombre:
            existente = db.scalar(
                select(Mascota).where(Mascota.nombre == datos.nombre)
            )
            if existente:
                raise ValueError("Ya existe otra mascota registrada con ese nombre")
        mascota.nombre = datos.nombre
    if datos.especie is not None:
        mascota.especie = datos.especie
    if datos.edad is not None:
        mascota.edad = datos.edad
    if datos.adoptada is not None:
        mascota.adoptada = datos.adoptada

    db.commit()
    db.refresh(mascota)
    return mascota


def eliminar(db: Session, mascota: Mascota) -> None:
    """Elimina una mascota de la base de datos"""
    db.delete(mascota)
    db.commit()
    