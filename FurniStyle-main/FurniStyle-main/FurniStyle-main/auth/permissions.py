import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from config.settings import Roles, Messages

class PermissionManager:
    """Clase para manejar permisos según roles"""

    # Definir permisos por rol
    PERMISOS = {
        Roles.ALTO_MANDO: {
            "ver_muebles": True,
            "agregar_muebles": True,
            "editar_muebles": True,
            "eliminar_muebles": True,
            "generar_reportes": True,
            "ver_historial": True,
            "gestionar_usuarios": True,
            "ver_todos_usuarios": True,
            "exportar_datos": True
        },
        Roles.EMPLEADO: {
            "ver_muebles": True,
            "agregar_muebles": True,
            "editar_muebles": False,
            "eliminar_muebles": False,
            "generar_reportes": False,
            "ver_historial": False,
            "gestionar_usuarios": False,
            "ver_todos_usuarios": False,
            "exportar_datos": False
        }
    }

    @staticmethod
    def tiene_permiso(rol: str, accion: str) -> bool:
        """
        Verifica si un rol tiene permiso para realizar una acción
        Args:
            rol: El rol del usuario
            accion: La acción a verificar (ej: "eliminar_muebles")
        Returns:bool: True si tiene permiso, False si no
        """

        if rol not in PermissionManager.PERMISOS:
            return False
        
        return PermissionManager.PERMISOS[rol].get(accion, False)
    
    @staticmethod
    def verificar_permiso(rol: str, accion: str) -> dict:
        """
        Verifica permiso y retorna un dict con el resultado
        Returns:dict con 'permitido' (bool) y 'mensaje' (str)
        """
        tiene_permiso = PermissionManager.tiene_permiso(rol, accion)

        if tiene_permiso:
            return {"permitido": True, "mensaje": "Permiso concedido"}
        else:
            return {"permitido": False, "mensaje": Messages.NO_PERMISSION}
        
    @staticmethod
    def obtener_permisos(rol: str) -> dict:
        """Retorna todos los permisos de un rol"""
        return PermissionManager.PERMISOS.get(rol, {})
    
    @staticmethod
    def puede_editar_usuarios(rol_usuario: str, rol_objetivo: str) -> bool:
        """
        Verifica si un usuario puede editar a otro según sus roles, Regla: Solo Alto Mando puede editar usuarios
        """
        return rol_usuario == Roles.ALTO_MANDO
    
    @staticmethod
    def puede_ver_usuarios(rol_usuario: str, id_usuario: int, id_objetivo: int) -> bool:
        """
        Verifica si un usuario puede ver la info de otro
        Regla: 
        - Alto Mando puede ver a todos
        - Empleados solo pueden ver su propio perfil
        """
        if rol_usuario == Roles.ALTO_MANDO:
            return True
        
        return id_usuario == id_objetivo
    
#Test del módulo
if __name__ == "__main__":
    print("=== TEST DE PERMISOS ===\n")

    #Test 1 - Alto Mando
    print("Permisos de Alto Mando:")
    permisos_admin = PermissionManager.obtener_permisos(Roles.ALTO_MANDO)
    for accion, permitido in permisos_admin.items():
        simbolo = "✅" if permitido else "❌"
        print(f" {simbolo} {accion}: {permitido} ")

    print("\nPermisos de Empleado:")
    permisos_empleado = PermissionManager.obtener_permisos(Roles.EMPLEADO)
    for accion, permitido in permisos_empleado.items():
        simbolo = "✅" if permitido else "❌"
        print(f" {simbolo} {accion}: {permitido} ")

    #Test 2 - Permisos específicos
    print("\n--- Tests específicos ---")
    print(f"¿Empleado puede eliminar muebles? {PermissionManager.tiene_permiso(Roles.EMPLEADO, 'eliminar_muebles')}")
    print(f"¿Alto Mando puede generar reportes? {PermissionManager.tiene_permiso(Roles.ALTO_MANDO, 'generar_reportes')}")

    print("\n=== TEST COMPLETADO ===")