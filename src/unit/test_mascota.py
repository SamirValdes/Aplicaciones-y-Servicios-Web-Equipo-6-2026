"""Pruebas de integracion para los endpoints de mascotas"""

from http import HTTPStatus
from uuid import uuid4

MASCOTA_VALIDA = {
    "nombre": "Toby",
    "especie": "Perro",
    "edad": 4,
    "adoptada": False,
}

MASCOTA_ACTUALIZADA = {
    "nombre": "Toby Max",
    "especie": "Perro",
    "edad": 5,
    "adoptada": True,
}


def _crear_mascota(cliente, datos=None):
    """Helper para crear una mascota y validar codigo 201"""
    respuesta = cliente.post("/mascotas", json=datos or MASCOTA_VALIDA)
    assert respuesta.status_code == HTTPStatus.CREATED.value
    return respuesta.json()


def test_listar_mascotas_devuelve_200_y_una_lista(cliente):
    """Verifica que GET /mascotas retorne 200 y contenga la mascota creada"""
    _crear_mascota(cliente)
    respuesta = cliente.get("/mascotas")

    assert respuesta.status_code == HTTPStatus.OK.value
    cuerpo = respuesta.json()
    assert isinstance(cuerpo, list)
    assert len(cuerpo) >= 1
    nombres = [masc["nombre"] for masc in cuerpo]
    assert MASCOTA_VALIDA["nombre"] in nombres


def test_listar_mascotas_vacio_devuelve_200_y_lista_vacia(cliente):
    """Verifica que GET /mascotas retorne 200 y una lista cuando no hay registros"""
    respuesta = cliente.get("/mascotas")

    assert respuesta.status_code == HTTPStatus.OK.value
    assert isinstance(respuesta.json(), list)


def test_obtener_mascota_devuelve_200(cliente):
    """Verifica que GET /mascotas/{id} retorne 200 y los datos esperados"""
    creada = _crear_mascota(cliente)
    respuesta = cliente.get(f"/mascotas/{creada['id']}")

    assert respuesta.status_code == HTTPStatus.OK.value
    cuerpo = respuesta.json()
    assert cuerpo["id"] == creada["id"]
    assert cuerpo["nombre"] == MASCOTA_VALIDA["nombre"]
    assert cuerpo["especie"] == MASCOTA_VALIDA["especie"]
    assert cuerpo["edad"] == MASCOTA_VALIDA["edad"]
    assert cuerpo["adoptada"] == MASCOTA_VALIDA["adoptada"]


def test_obtener_mascota_inexistente_devuelve_404(cliente):
    """Verifica que GET /mascotas/{id} retorne 404 si el UUID no existe"""
    respuesta = cliente.get(f"/mascotas/{uuid4()}")

    assert respuesta.status_code == HTTPStatus.NOT_FOUND.value
    assert respuesta.json()["detail"] == "Mascota no encontrada"


def test_crear_mascota_devuelve_201(cliente):
    """Verifica que POST /mascotas cree el registro y retorne 201"""
    respuesta = cliente.post("/mascotas", json=MASCOTA_VALIDA)

    assert respuesta.status_code == HTTPStatus.CREATED.value
    cuerpo = respuesta.json()
    assert "id" in cuerpo
    assert cuerpo["nombre"] == MASCOTA_VALIDA["nombre"]
    assert cuerpo["especie"] == MASCOTA_VALIDA["especie"]
    assert cuerpo["edad"] == MASCOTA_VALIDA["edad"]
    assert cuerpo["adoptada"] == MASCOTA_VALIDA["adoptada"]


def test_crear_mascota_con_nombre_vacio_devuelve_422(cliente):
    """Verifica que POST /mascotas retorne 422 ante datos invalidos"""
    respuesta = cliente.post(
        "/mascotas",
        json={"nombre": "", "especie": "Perro", "edad": 4, "adoptada": False},
    )

    assert respuesta.status_code == HTTPStatus.UNPROCESSABLE_ENTITY.value


def test_actualizar_mascota_devuelve_200(cliente):
    """Verifica que PUT /mascotas/{id} actualice los campos y retorne 200"""
    creada = _crear_mascota(cliente)
    respuesta = cliente.put(
        f"/mascotas/{creada['id']}",
        json=MASCOTA_ACTUALIZADA,
    )

    assert respuesta.status_code == HTTPStatus.OK.value
    cuerpo = respuesta.json()
    assert cuerpo["id"] == creada["id"]
    assert cuerpo["nombre"] == MASCOTA_ACTUALIZADA["nombre"]
    assert cuerpo["especie"] == MASCOTA_ACTUALIZADA["especie"]
    assert cuerpo["edad"] == MASCOTA_ACTUALIZADA["edad"]
    assert cuerpo["adoptada"] == MASCOTA_ACTUALIZADA["adoptada"]


def test_actualizar_mascota_inexistente_devuelve_404(cliente):
    """Verifica que PUT /mascotas/{id} retorne 404 si el UUID no existe"""
    respuesta = cliente.put(f"/mascotas/{uuid4()}", json=MASCOTA_ACTUALIZADA)

    assert respuesta.status_code == HTTPStatus.NOT_FOUND.value
    assert respuesta.json()["detail"] == "Mascota no encontrada"


def test_borrar_mascota_creada_devuelve_204(cliente):
    """Verifica que DELETE /mascotas/{id} elimine el registro y retorne 204"""
    creada = _crear_mascota(cliente)

    respuesta = cliente.delete(f"/mascotas/{creada['id']}")

    assert respuesta.status_code == HTTPStatus.NO_CONTENT.value
    consulta = cliente.get(f"/mascotas/{creada['id']}")
    assert consulta.status_code == HTTPStatus.NOT_FOUND.value


def test_borrar_mascota_inexistente_devuelve_404(cliente):
    """Verifica que DELETE /mascotas/{id} retorne 404 si el UUID no existe"""
    respuesta = cliente.delete(f"/mascotas/{uuid4()}")

    assert respuesta.status_code == HTTPStatus.NOT_FOUND.value
    assert respuesta.json()["detail"] == "Mascota no encontrada"
    