import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))  # Agregar el directorio raíz al path

import sqlite3
from config.settings import DB_PATH
from datetime import datetime

def crear_tablas():
    """Crea todas las tablas necesarias en la base de datos"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    #Tabla de Usuarios
    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT UNIQUE NOT NULL,
            rol TEXT CHECK(rol IN ('Alto Mando', 'Empleado')) NOT NULL,
            nombre_completo TEXT,
            email TEXT,
            activo INTEGER DEFAULT 1,
            fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
            ultima_sesion DATETIME
        )
    ''')

    #Tabla de Muebles
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS muebles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT,
            material TEXT,
            color TEXT,
            dimensiones TEXT,
            descripcion TEXT,
            precio REAL DEFAULT 0.0,
            stock INTEGER DEFAULT 0,
            ubicacion TEXT,
            qr_path TEXT,
            imagen_path TEXT,
            estado TEXT DEFAULT 'Disponible',
            fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
            fecha_actualizacion DATETIME DEFAULT CURRENT_TIMESTAMP,
            registrado_por INTEGER,
            FOREIGN KEY (registrado_por) REFERENCES usuarios(id)
        )
    ''')

    #Tabla de Historial (Para Auditoría)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historial (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mueble_id INTEGER,
            usuario_id INTEGER,
            accion TEXT NOT NULL,
            detalles TEXT,
            fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (mueble_id) REFERENCES muebles(id),
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        )
    ''')

    #Indices para mejorar rendimiento
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_muebles_categoria ON muebles(categoria)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_muebles_nombre ON muebles(nombre)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_historial_fecha ON historial(fecha)')

    conn.commit()
    conn.close()

    print("✓ Tablas creadas exitosamente.")

def crear_usuario_admin_default():
    """Crea un usuario admin por defecto si no existe"""
    import bcrypt

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Verificar si ya existe algún usuario
    cursor.execute("SELECT COUNT(*) FROM usuarios")
    count = cursor.fetchone()[0]

    if count == 0:
        # Crear usuario admin por defecto
        username = "admin"
        password = "admin123"  # Cambiar esta contraseña por una más segura
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        cursor.execute('''
            INSERT INTO usuarios (username, password_hash, rol, nombre_completo, email)
            VALUES (?, ?, ?, ?, ?)
        ''', (username, password_hash, 'Alto Mando', 'Administrador', 'admin@empresa.com'))
        
        conn.commit()
        print(f"✓ Usuario administrador creado: {username} / {password}")
        print("  ⚠️ IMPORTANTE: Cambia esta contraseña después del primer login")
    
    conn.close()

def insertar_datos_prueba():
    """Inserta algunos muebles de prueba (opcional)"""

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Verificar si ya existen muebles
    cursor.execute("SELECT COUNT(*) FROM muebles")
    count = cursor.fetchone()[0]

    if count == 0:
        muebles_prueba = [
            ("Silla Ejecutiva", "Sillas", "Cuero sintético", "Negro", "60x60x120 cm", 
             "Silla ergonómica con respaldo alto", 250.00, 15, "Almacén A", 1),
            ("Escritorio Moderno", "Escritorios", "Madera", "Blanco", "140x70x75 cm",
             "Escritorio con cajones laterales", 450.00, 8, "Almacén A", 1),
            ("Estantería Industrial", "Estanterías", "Metal", "Gris", "100x40x180 cm",
             "5 niveles ajustables", 320.00, 12, "Almacén B", 1),
            ("Mesa de Reuniones", "Mesas", "Madera", "Marrón", "200x100x75 cm",
             "Para 8 personas", 680.00, 3, "Almacén B", 1),
            ("Archivador Vertical", "Archivadores", "Metal", "Gris", "45x60x130 cm",
             "4 cajones con cerradura", 280.00, 10, "Almacén C", 1)
        ]

        cursor.executemany('''
            INSERT INTO muebles (nombre, categoria, material, color, dimensiones, 
                               descripcion, precio, stock, ubicacion, registrado_por)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', muebles_prueba)
        
        conn.commit()
        print(f"✓ {len(muebles_prueba)} muebles de prueba insertados")
    
    conn.close()

def inicializar_base_datos(incluir_datos_prueba=True):
    """Función principal para inicializar la base de datos"""
    print("Inicializando base de datos...")
    print(f"Ruta: {DB_PATH}")

    crear_tablas()
    crear_usuario_admin_default()

    if incluir_datos_prueba:
        insertar_datos_prueba()

    print("✓ Base de datos inicializada exitosamente\n")

#Ejecutar si se corre este archivo directamente
if __name__ == "__main__":
    inicializar_base_datos(incluir_datos_prueba=True)
