import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))  # Agregar el directorio raíz al path

import sqlite3
from config.settings import DB_PATH
from contextlib import contextmanager

class DatabaseManager:
    """Clase para gestionar la conexión a la base de datos"""

    @staticmethod
    @contextmanager
    def get_connection():
        """Context manager para manejar conexiones de forma segura"""
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row  # Permite acceder a las columnas por nombre
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            print(f"Error en la transacción: {e}")
            raise
        finally:
            conn.close()

    @staticmethod
    def execute_query(query, params=None):
        """Ejecuta una consulta y retorna los resultados"""
        with DatabaseManager.get_connection() as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchall()
        
    @staticmethod
    def execute_update(query, params=None):
        """Ejecuta una actualización (INSERT, UPDATE, DELETE)"""
        with DatabaseManager.get_connection() as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.lastrowid # Retorna el ID del último registro insertado
        
#Funciones auxiliares para operaciones comunes
def obtener_uno(query, params=None):
    """Ejecuta una consulta y retorna un solo resultado"""
    with DatabaseManager.get_connection() as conn:
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor.fetchone()
    
def obtener_todos(query, params=None):
    """Ejecuta una consulta y retorna todos los resultados"""
    return DatabaseManager.execute_query(query, params)

def insertar(query, params):
    """Inserta un registro y retorna el ID generado"""
    return DatabaseManager.execute_update(query, params)

def actualizar(query, params):
    """Actualiza registros"""
    return DatabaseManager.execute_update(query, params)

def eliminar(query, params):
    """Elimina registros"""
    return DatabaseManager.execute_update(query, params)

if __name__ == "__main__":
    try:
        with DatabaseManager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT sqlite_version()")
            version = cursor.fetchone()[0]
            print(f"✓ Conexión exitosa a SQLite versión: {version}")
            print(f"✓ Base de datos: {DB_PATH}")
    except Exception as e:
        print(f"✗ Error de Conexión: {e}")
