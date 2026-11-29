"""Pruebas unitarias para las operaciones CRUD de mascota"""

from uuid import uuid4

from src.crud.mascota import obtener_por_id


# pylint: disable=too-few-public-methods
class DbFalsa:
    """Simulacion minima de sesion de base de datos"""

    def get(self, _modelo, _identificador):
        """Simula la consulta por identificador retornando None"""
        return None


def test_obtener_por_id_devuelve_none_si_no_existe():
    """Verifica que obtener_por_id retorne None cuando el UUID no existe"""
    resultado = obtener_por_id(DbFalsa(), uuid4())
    assert resultado is None
    