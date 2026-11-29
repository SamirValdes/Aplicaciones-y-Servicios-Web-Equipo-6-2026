"""Módulo principal de la aplicación FastAPI"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.database.database import Base, engine

# Los imports registran las entidades en Base.metadata antes de create_all.
# pylint: disable=unused-import
from src.entities.estudiante import Estudiante
from src.entities.persona import Persona
from src.entities.producto import Producto
from src.entities.mascota import Mascota

# pylint: enable=unused-import

# Importación de routers de cada módulo
from src.api.estudiante import router as estudiantes_router
from src.api.producto import router as productos_router
from src.api.persona import router as personas_router
from src.api.mascota import router as mascotas_router

@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Manejador del ciclo de vida para inicializar la base de datos"""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="API Equipo 6 - ITM 2026-2",
    description="API REST con FastAPI, SQLAlchemy y Neon PostgreSQL",
    version="1.0.0",
    lifespan=lifespan,
)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "https://aplicaciones-web-2026-t2.web.app",
    ],
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Registro de routers
app.include_router(estudiantes_router)
app.include_router(productos_router)
app.include_router(personas_router)
app.include_router(mascotas_router)


@app.get("/")
def inicio():
    """Endpoint raiz que retorna la informacion basica de la API"""
    return {
        "mensaje": "API - Aplicaciones y servicios web ITM 2026-2",
        "docs": "/docs",
    }
