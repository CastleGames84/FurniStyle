"""
Módulo de base de datos para FurniStyle
Gestión de SQLite y operaciones CRUD
"""

from .connection import DatabaseManager, obtener_todos, obtener_uno, insertar, actualizar, eliminar
from .queries import MuebleDB, HistorialDB

__all__ = [
    'DatabaseManager',
    'obtener_uno',
    'obtener_todos',
    'insertar',
    'actualizar',
    'eliminar',
    'MuebleDB',
    'HistorialDB'
]
