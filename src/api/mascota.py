"""Módulo de rutas (endpoints) para la API de mascotas"""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.crud import mascota as repo
from src.database.database import get_db
from src.schemas.mascota import MascotaCreate, MascotaRead, MascotaUpdate

router = APIRouter(prefix="/mascotas", tags=["mascotas"])


@router.get("", response_model=list[MascotaRead])
def listar_mascotas(db: Session = Depends(get_db)):
    """Obtiene la lista de todas las mascotas"""
    return repo.listar(db)


@router.get("/{mascota_id}", response_model=MascotaRead)
def obtener_mascota(mascota_id: UUID, db: Session = Depends(get_db)):
    """Obtiene una mascota específica por su ID"""
    mascota = repo.obtener_por_id(db, mascota_id)
    if mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return mascota


@router.post(
    "",
    response_model=MascotaRead,
    status_code=status.HTTP_201_CREATED,
)
def crear_mascota(datos: MascotaCreate, db: Session = Depends(get_db)):
    """Crea una nueva mascota en la base de datos"""
    try:
        return repo.crear(db, datos)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e


@router.put("/{mascota_id}", response_model=MascotaRead)
def actualizar_mascota(
    mascota_id: UUID,
    datos: MascotaUpdate,
    db: Session = Depends(get_db),
):
    """Actualiza los datos de una mascota existente"""
    mascota = repo.obtener_por_id(db, mascota_id)
    if mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    try:
        return repo.actualizar(db, mascota, datos)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e


@router.delete("/{mascota_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_mascota(mascota_id: UUID, db: Session = Depends(get_db)):
    """Elimina una mascota de la base de datos"""
    mascota = repo.obtener_por_id(db, mascota_id)
    if mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    repo.eliminar(db, mascota)
    