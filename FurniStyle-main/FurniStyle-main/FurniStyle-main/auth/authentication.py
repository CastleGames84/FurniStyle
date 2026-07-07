import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

import bcrypt
import sqlite3
from datetime import datetime
from config.settings import DB_PATH, Roles, Messages
from database.connection import obtener_uno , insertar, actualizar

class AuthManager:
    """Clase para manejar autenticación de usuarios"""

    @staticmethod
    def hash_password(password: str) -> bytes:
        """Hashea una contraseña usando bcrypt"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    
    @staticmethod
    def verificar_password(pasword: str, password_hash: bytes) -> bool:
        """Verifica si una contraseña coincide con su hash"""
        return bcrypt.checkpw(pasword.encode('utf-8'), password_hash)
    
    @staticmethod
    def registrar_usuario(username: str, password: str, rol: str, nombre_completo: str = "", email: str = "") -> dict:
        """
        Registra un nuevo usuario
        Returns: dict con 'success' (bool) y 'message' (str)
        """
        #Validaciones básicas
        if not username or not password:
            return {"success": False, "message": Messages.FILL_ALL_FIELDS}
        
        if len(password) < 6:
            return {"success": False, "message": "La contraseña debe tener al menos 6 caracteres"}
        
        if rol not in Roles.get_all():
            return {"success": False, "message": f"Rol inválido. Debe ser: {','.join(Roles.get_all())}"}
        
        #Verificar si el usuario ya existe
        usuario_existe = obtener_uno(
            "SELECT id FROM usuarios WHERE username = ?",
            (username,)
        )

        if usuario_existe:
            return {"success": False, "message": Messages.USERNAME_EXISTS}
        
        #Hashear constraseña
        password_hash = AuthManager.hash_password(password)

        #Intentar usuario
        try:
            usuario_id = insertar(
                """INSERT INTO usuarios (username, password_hash, rol, nombre_completo, email) VALUES (?, ?, ?, ?, ?)""",
                (username, password_hash, rol, nombre_completo, email)
            )

            return {
                "success": True,
                "message": Messages.REGISTER_SUCCESS,
                "usuario_id": usuario_id
            }
        except Exception as e:
            return {"success": False, "message": f"Error al registrar: {str(e)}"}
    
    @staticmethod
    def login(username: str, password: str) -> dict:
        """
        Intenta hacer login con las credenciales
        Returns: dict con 'success' (bool), 'message' (str) y datos del usuario si es exitoso
        """

        if not username or not password:
            return {"success": False, "message": Messages.FILL_ALL_FIELDS}
        
        #Buscar usuario
        usuario = obtener_uno(
            """SELECT id, username, password_hash, rol, nombre_completo, email, activo FROM usuarios WHERE username = ?""",
            (username,)
        )

        if not usuario:
            return {"success": False, "message": Messages.LOGIN_FAILED}
        
        #Verificar si esta activo
        if not usuario['activo']:
            return {"success": False, "message": "Usuario desactivado"}
        
        #Verificar contreseña
        if not AuthManager.verificar_password(password, usuario['password_hash']):
            return {"success": False, "message": Messages.LOGIN_FAILED}
        
        #Actualizar ultima sesion
        actualizar(
            "UPDATE usuarios SET ultima_sesion = ? WHERE id = ?",
            (datetime.now(), usuario['id'])
        )

        #Login Exitoso
        return {
            "success": True,
            "message": Messages.LOGIN_SUCCESS,
            "usuario": {
                "id": usuario['id'],
                "username": usuario['username'],
                "rol": usuario['rol'],
                "nombre_completo": usuario['nombre_completo'],
                "email": usuario['email']
            }
        }
    
    @staticmethod
    def cambiar_password(usuario_id: int, password_actual: str, password_nueva: str) -> dict:
        """Cambia la contraseña de un usuario"""

        #Obtener usuario
        usuario = obtener_uno(
            "SELECT password_hash FROM usuarios WHERE id = ?",
            (usuario_id,)
        )

        if not usuario:
            return {"success": False, "message": "Usuario no encontrado"}
        
        #Verificar contrseña actual
        if not AuthManager.verificar_password(password_actual, usuario['password_hash']):
            return {"success": False, "message": "Contraseña actual incorrecta"}
        
        #Validar nueva contraseña
        if len(password_nueva) < 6:
            return {"success": False, "message": "La nueva contraseña debe tener al menos 6 caracteres"}
        
        #Actualizar contraseña
        nuevo_hash = AuthManager.hash_password(password_nueva)
        actualizar(
            "UPDATE usuarios SET password_hash = ? WHERE id = ?",
            (nuevo_hash, usuario_id)
        )

        return {"success": True, "message":"Contraseña actualizada correctamente"}
    
#Tests
if __name__ == "__main__":
    print("=== TEST DE AUTENTICACIÓN ===\n")

    #Test 1 - Registrar Usuario
    print("1. Registrando usuario de prueba...")
    resultado = AuthManager.registrar_usuario(
        username="empleado1",
        password="test123",
        rol=Roles.EMPLEADO,
        nombre_completo="Joseph Joestar",
        email="joseph@empresa.com"
    )
    print(f" {resultado['message']} ")

    #Test 2 - Login Exitoso
    print("\n2. Login con credenciales correctas...")
    resultado = AuthManager.login("admin", "admin123")
    if resultado['success']:
        print(f"✓ {resultado['message']}")
        print(f"Usuario: {resultado['usuario']['username']}")
        print(f"Rol: {resultado['usuario']['rol']}")
    else:
        print(f"✗ {resultado['message']}")

    #Test 3 - Login Fallado
    print("\n3 Login con contraseña incorrecta...")
    resultado = AuthManager.login("admin", "wrong_password")
    print(f" {resultado['message']}")

    print("\n=== TEST COMPLETADO ===")