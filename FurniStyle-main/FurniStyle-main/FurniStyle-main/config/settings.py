import os
from pathlib import Path

#Rutas base
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
QR_DIR = DATA_DIR / "qr_codes"
REPORTS_DIR = DATA_DIR / "reports"
DB_PATH = DATA_DIR / "database.db"

#Rutas para Assets
ASSETS_DIR = BASE_DIR / "assets"
IMAGES_DIR = ASSETS_DIR / "images"
LOGIN_IMAGE = IMAGES_DIR / "login_image.jpg"
REGISTER_IMAGE = IMAGES_DIR / "register_image.webp"

#Crear directorios si no existen
QR_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

#Configuraciones de la app
APP_NAME = "FurniStyle"
APP_VERSION = "1.0.0"
COMPANY_NAME = "FurniStyle S.A."

#Roles
class Roles:
    ALTO_MANDO = "ALto Mando"
    EMPLEADO = "Empleado"

    @staticmethod
    def get_all():
        return [Roles.ALTO_MANDO, Roles.EMPLEADO]
    
#Configuración de los QR
QR_CONFIG = {
    "version": 1,
    "box_size": 10,
    "border": 4,
    "fillcolor": "black",
    "back_color": "white"
} 

#Configuración de PDF
PDF_CONFIG = {
    "title_font_size": 16,
    "header_font_size": 12,
    "body_font_size": 10,
    "margin": 10
}

#Categorías de muebles
CATEGORIAS_MUEBLES = [
    "Sillas",
    "Mesas",
    "Escritorios",
    "Estanterías",
    "Archivadores",
    "Sillones",
    "Armarios",
    "Otro"
]

#Materiales de muebles
MATERIALES = [
    "Madera",
    "Metal",
    "Plástico",
    "Vidrio",
    "Mixto",
    "Otro"
]

#Colores comunes
COLORES = [
    "Blanco",
    "Negro",
    "Gris",
    "Marrón",
    "Beige",
    "Azul",
    "Rojo",
    "Verde",
    "Otro"
]

#Mensajes de la APP
class Messages:
    #Login
    LOGIN_SUCCESS = "Inicio de sesión exitoso"
    LOGIN_FAILED = "Usuario o contraseña incorrectos"
    
    #Registro
    REGISTER_SUCCESS = "Usuario registrado exitosamente"
    REGISTER_FAILED = "Error al registrar usuario"
    USERNAME_EXISTS = "El nombre de usuario ya existe"
    
    #Muebles
    MUEBLE_ADDED = "Mueble agregado exitosamente"
    MUEBLE_UPDATED = "Mueble actualizado exitosamente"
    MUEBLE_DELETED = "Mueble eliminado exitosamente"

    #Permisos
    NO_PERMISSION = "No tienes permisos para realizar esta acción"
    
    #Validaciones
    FILL_ALL_FIELDS = "Por favor completa todos los campos obligatorios"
    INVALID_PRICE = "El precio debe ser un número válido"
    INVALID_STOCK = "El stock debe ser un número entero"

print(f"✓ Configuración cargada correctamente: {APP_NAME} v{APP_VERSION}")
