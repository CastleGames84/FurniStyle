import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from datetime import datetime
from database.connection import obtener_uno, obtener_todos, insertar, actualizar, eliminar
from models.mueble import Mueble
from typing import List, Optional

class MuebleDB:
    """Clase para gestionar operaciones de muebles en la base de datos"""

    @staticmethod
    def crear_mueble(mueble: Mueble, usuario_id: int) -> dict:
        """
        Crea un nuevo mueble en la base de datos
        Returns:dict con 'success' (bool), 'message' (str) y 'mueble_id' si es exitoso
        """

        #Validar mueble
        errores = mueble.validar()
        if errores:
            return {"success": False, "message": "; ".join(errores)}
        
        try:
            mueble_id = insertar(
                """INSERT INTO muebles 
                   (nombre, categoria, material, color, dimensiones, descripcion,
                    precio, stock, ubicacion, estado, registrado_por)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                   (mueble.nombre, mueble.categoria, mueble.material, mueble.color,
                    mueble.dimensiones, mueble.descripcion, mueble.precio, mueble.stock,
                    mueble.ubicacion, mueble.estado, usuario_id)
            )

            #Registrar en el historial
            HistorialDB.registrar_accion(
                mueble_id=mueble_id,
                usuario_id=usuario_id,
                accion="CREAR",
                detalles=f"Mueble '{mueble.nombre}' creado"
            )

            return{
                "success": True,
                "message": "Mueble creado exitosamente",
                "mueble_id": mueble_id
            }
        except Exception as e:
            return {"success": False, "message": f"Error al crear mueble: {str(e)}"}
        
    @staticmethod
    def obtener_mueble(mueble_id: int) -> Optional[Mueble]:
        """Obtiene un mueble por su ID"""
        resultado = obtener_uno(
            "SELECT * FROM muebles WHERE id = ?",
            (mueble_id,)
        )

        if resultado:
            return Mueble.from_dict(dict(resultado))
        return None
    
    @staticmethod
    def obtener_todos_muebles() -> List[Mueble]:
        """Obtiene todos los muebles de la base de datos"""
        resultados = obtener_todos("SELECT * FROM muebles ORDER BY fecha_registro DESC")
        return [Mueble.from_dict(dict(row)) for row in resultados]
    
    @staticmethod
    def actualizar_mueble(mueble: Mueble, usuario_id: int) -> dict:
        """Actualiza un mueble existente en la base de datos"""

        #Validar mueble
        errores = mueble.validar()
        if errores:
            return {"success": False, "message": "; ".join(errores)}
        
        try:
            actualizar(
                """UPDATE muebles SET 
                   nombre = ?, categoria = ?, material = ?, color = ?, dimensiones = ?,
                   descripcion = ?, precio = ?, stock = ?, ubicacion = ?, estado = ?
                   WHERE id = ?""",
                   (mueble.nombre, mueble.categoria, mueble.material, mueble.color,
                    mueble.dimensiones, mueble.descripcion, mueble.precio, mueble.stock,
                    mueble.ubicacion, mueble.estado, mueble.id)
            )

            #Registrar en el historial
            HistorialDB.registrar_accion(
                mueble_id=mueble.id,
                usuario_id=usuario_id,
                accion="ACTUALIZAR",
                detalles=f"Mueble '{mueble.nombre}' actualizado"
            )

            return{"success": True, "message": "Mueble actualizado exitosamente"}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar mueble: {str(e)}"}
        
    @staticmethod
    def eliminar_mueble(mueble_id: int, usuario_id: int) -> dict:
        """Elimina un mueble de la base de datos"""
        try:
            #Obtener el nombre del mueble
            mueble = MuebleDB.obtener_mueble(mueble_id)
            nombre = mueble.nombre if mueble else "Desconocido"

            #eliminar el mueble
            eliminar("DELETE FROM muebles WHERE id = ?", (mueble_id,))

            #Registrar en el historial
            HistorialDB.registrar_accion(
                mueble_id=mueble_id,
                usuario_id=usuario_id,
                accion="ELIMINAR",
                detalles=f"Mueble con ID {mueble_id} eliminado"
            )

            return {"success": True, "message": "Mueble eliminado exitosamente"}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar mueble: {str(e)}"}
        
    @staticmethod
    def actualizar_qr_path(mueble_id: int, qr_path: str) -> bool:
        """Actualiza la ruta del código QR del mueble"""
        try:
            actualizar(
                "UPDATE muebles SET qr_path = ? WHERE id = ?",
                (qr_path, mueble_id)
            )
            return True
        except:
            return False
        
    @staticmethod
    def buscar_muebles(termino: str = "", categoria: str = "", precio_min: float = None, precio_max: float = None) -> List[Mueble]:
        """Busca muebles por filtros
        Args:
            termino: Término de búsqueda en nombre, descripción, material
            categoria: Filtrar por categoría
            precio_min: Precio mínimo
            precio_max: Precio máximo"""
        query = "SELECT * FROM muebles WHERE 1=1"
        params = []

        if termino:
            query += " AND (nombre LIKE ? OR descripcion LIKE ? OR material LIKE ?)"
            termino_busqueda = f"%{termino}%"
            params.extend([termino_busqueda, termino_busqueda, termino_busqueda])

        if categoria and categoria != "Todas":
            query += " AND categoria = ?"
            params.append(categoria)

        if precio_min is not None:
            query += " AND precio >= ?"
            params.append(precio_min)

        if precio_max is not None:
            query += " AND precio <= ?"
            params.append(precio_max)

        query += " ORDER BY fecha_registro DESC"

        resultados = obtener_todos(query, params if params else None)
        return [Mueble.from_dict(dict(row)) for row in resultados]
    
    @staticmethod
    def obtener_estadisticas() -> dict:
        """Obtiene estadísticas de los muebles"""
        total = obtener_uno("SELECT COUNT(*) AS total FROM muebles")
        valor_total = obtener_uno("SELECT SUM(precio * stock) AS valor_total FROM muebles")
        por_categoria = obtener_todos("SELECT categoria, COUNT(*) AS cantidad FROM muebles GROUP BY categoria")

        return {
            "total_muebles": total['total'] if total else 0,
            "valor_inventario": valor_total['valor_total'] if valor_total and valor_total['valor_total'] else 0,
            "por_categoria": [dict(row) for row in por_categoria] if por_categoria else [],
        }
    
class HistorialDB:
    """Clase para gestionar el historial de acciones en la base de datos"""

    @staticmethod
    def registrar_accion(usuario_id: int, accion: str, detalles: str = "", mueble_id: int = None):
        """Registra una acción en el historial"""

        try:
            insertar(
                """INSERT INTO historial (mueble_id, usuario_id, accion, detalles)
                   VALUES (?, ?, ?, ?)""",
                   (mueble_id, usuario_id, accion, detalles)
            )
        except Exception as e:
            print(f"Error al registrar historial: {e}")

    @staticmethod
    def obtener_historial(limite: int = 50) -> list:
        """Obtiene el historial de acciones"""
        return obtener_todos(
            """SELECT h.*, u.username, m.nombre AS mueble_nombre
               FROM historial h 
               LEFT JOIN usuarios u ON h.usuario_id = u.id 
               LEFT JOIN muebles m ON h.mueble_id = m.id
               ORDER BY h.fecha DESC
               LIMIT ?""",
            (limite,)
        )
        
    @staticmethod
    def obtener_historial_por_mueble(mueble_id: int) -> list:
        """Obtiene el historial de acciones para un mueble específico"""
        return obtener_todos(
            """SELECT h.*, u.username 
               FROM historial h 
               LEFT JOIN usuarios u ON h.usuario_id = u.id 
               WHERE h.mueble_id = ?
               ORDER BY h.fecha DESC""",
            (mueble_id,)
        )
    
#Test
if __name__ == "__main__":
    print("=== TEST DE QUERIES ===\n")

    #Test 1 - Obtener todos los muebles
    print("1. Obteniendo todos los muebles....")
    muebles = MuebleDB.obtener_todos_muebles()
    print(f"Total de muebles: {len(muebles)} muebles")

    #Test 2 - Buscar muebles
    print("\n2. Buscando 'Mesas'....")
    resultados = MuebleDB.buscar_muebles(termino="Mesas")
    print(f"Encontrados: {len(resultados)} resultados")

    #Test 3 - Obtener estadísticas
    print("\n3. Estadísticas generales....")
    stats = MuebleDB.obtener_estadisticas()
    print(f"Total muebles: {stats['total_muebles']}")
    print(f"Valor inventario: ${stats['valor_inventario']:.2f}")

    print("\n=== FIN DE TESTS ===")