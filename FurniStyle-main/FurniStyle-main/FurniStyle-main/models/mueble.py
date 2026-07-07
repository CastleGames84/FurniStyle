import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from datetime import datetime
from dataclasses import dataclass
from typing import Optional

@dataclass
class Mueble:
    """Clase que representa un mueble"""
    id: Optional[int] = None
    nombre: str = ""
    categoria: str = ""
    material: str = ""
    color: str = ""
    dimensiones: str = ""
    descripcion: str = ""
    precio: float = 0.0
    stock: int = 0
    ubicacion: str = ""
    qr_path: Optional[str] = None
    imagen_path: Optional[str] = None
    estado: str = "Disponible"
    fecha_registro: Optional[datetime] = None
    fecha_actualizacion: Optional[datetime] = None
    registrado_por: Optional[str] = None

    def to_dict(self):
        """Convierte el mueble a diccionario"""
        return {
        'id': self.id,
        'nombre': self.nombre,
        'categoria': self.categoria,
        'material': self.material,
        'color': self.color,
        'dimensiones': self.dimensiones,
        'descripcion': self.descripcion,
        'precio': self.precio,
        'stock': self.stock,
        'ubicacion': self.ubicacion,
        'qr_path': self.qr_path,
        'imagen_path': self.imagen_path,
        'estado': self.estado,
        'fecha_registro': self.fecha_registro,
        'fecha_actualizacion': self.fecha_actualizacion,
        'registrado_por': self.registrado_por
    }

    @staticmethod
    def from_dict(data: dict):
        """Crea un mueble a partir de un diccionario"""
        return Mueble(
            id=data.get('id'),
            nombre=data.get('nombre', ''),
            categoria=data.get('categoria', ''),
            material=data.get('material', ''),
            color=data.get('color', ''),
            dimensiones=data.get('dimensiones', ''),
            descripcion=data.get('descripcion', ''),
            precio=data.get('precio', 0.0),
            stock=data.get('stock', 0),
            ubicacion=data.get('ubicacion', ''),
            qr_path=data.get('qr_path'),
            imagen_path=data.get('imagen_path'),
            estado=data.get('estado', "Disponible"),
            fecha_registro=data.get('fecha_registro'),
            fecha_actualizacion=data.get('fecha_actualizacion'),
            registrado_por=data.get('registrado_por')
        )
    
    def validar(self):
        """Valida que los datos del mueble sean correctos"""
        errores = []

        if not self.nombre or self.nombre.strip() == "":
            errores.append("El nombre del mueble es obligatorio.")

        if self.precio < 0:
            errores.append("El precio no puede ser negativo.")

        if self.stock < 0:
            errores.append("El stock no puede ser negativo.")

        return errores
    
#Test
if __name__ == "__main__":
    mueble = Mueble(
        nombre="Silla Ejecutiva",
        categoria="Sillas",
        precio=150.0,
        stock=10
    )

    print(f"Mueble creeado: {mueble.nombre}")
    print(f"Validación: {mueble.validar()}")

    #Convertir a dict
    print(f"\nDiccionario: {mueble.to_dict()}")

    print("\n=== TEST COMPLETADO ===")