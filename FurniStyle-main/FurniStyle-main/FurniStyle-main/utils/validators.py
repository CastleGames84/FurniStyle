import re
from typing import List, Tuple

class Validators:
    """Clase con validadores"""

    @staticmethod
    def validar_email(email: str) -> Tuple[bool, str]:
        """Valida el formato del correo electrónico"""
        if not email:
            return True, ""
        
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(patron, email):
            return True, ""
        return False, "El formato del correo electrónico es inválido."
    
    @staticmethod
    def validar_precio(precio_str: str) -> Tuple[bool,float, str]:
        """Valida y convierte un precio
        Returns:
        (es_valido, precio_float, mensaje_error)"""

        if not precio_str:
            return True, 0.0, ""
        
        try:
            precio = float(precio_str.replace(',', '.'))
            if precio < 0:
                return False, 0.0, "El precio no puede ser negativo."
            return True, precio, ""
        except ValueError:
            return False, 0.0, "El precio debe ser un número válido."
        
    @staticmethod
    def validar_stock(stock_str: str) -> Tuple[bool,int, str]:
        """Valida y convierte stock
        Returns:
        (es_valido, stock_int, mensaje_error)"""

        if not stock_str:
            return True, 0, ""
        
        try:
            stock = int(stock_str)
            if stock < 0:
                return False, 0, "El stock no puede ser negativo."
            return True, stock, ""
        except ValueError:
            return False, 0, "El stock debe ser un número entero."
        
    @staticmethod
    def validar_texto_requerido(texto: str, nombre_campo: str) -> Tuple[bool, str]:
        """Valida que el texto no esté vacío"""
        if not texto or texto.strip() == "":
            return False, f"El campo '{nombre_campo}' es obligatorio."
        return True, ""
    
    @staticmethod
    def validar_longitud(texto: str, min_len: int = None, max_len: int = None, nombre_campo: str = "Campo") -> Tuple[bool, str]:
        """Valida la longitud del texto"""
        longitud = len(texto) if texto else 0

        if min_len and longitud < min_len:
            return False, f"'{nombre_campo}' debe tener al menos {min_len} caracteres."
        
        if max_len and longitud > max_len:
            return False, f"'{nombre_campo}' no puede tener más de {max_len} caracteres."
        
        return True, ""
    
#Tests
if __name__ == "__main__":
    print("=== TEST DE VALIDATORS ===\n")

    #Test email
    print("1. Validando Email....")
    valido, msg= Validators.validar_email("test@ejemplo.com")
    print(f" 'test@ejemplo.com': {valido} - {msg}")

    valido, msg= Validators.validar_email("invalido")
    print(f" 'invalido': {valido} - {msg}")

    #Test precio
    print("\n2. Validando Precio....")
    valido, precio, msg = Validators.validar_precio("250.50")
    print(f" '250.50': {valido} - ${precio}")

    valido, precio, msg = Validators.validar_precio("-10")
    print(f" '-10': {valido} - {msg}")

    #Test stock
    print("\n3. Validando Stock....")
    valido, stock, msg = Validators.validar_stock("15")
    print(f" '15': {valido} - {stock} unidades")

    print("\n=== TEST COMPLETADO ===")