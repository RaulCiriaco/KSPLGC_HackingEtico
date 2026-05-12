import random
import string

class PasswordGenerator:
    """PUNTO 2: Generador de contraseñas seguras"""
    
    @staticmethod
    def generar(longitud, incluir_mayus=True, incluir_minus=True, 
                incluir_numeros=True, incluir_especiales=True):
        
        if longitud < 8:
            raise ValueError("La longitud mínima es 8 caracteres")
        
        caracteres = ""
        if incluir_mayus:
            caracteres += string.ascii_uppercase
        if incluir_minus:
            caracteres += string.ascii_lowercase
        if incluir_numeros:
            caracteres += string.digits
        if incluir_especiales:
            caracteres += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        if not caracteres:
            raise ValueError("Debe seleccionar al menos un tipo de caracter")
        
        # Asegurar al menos uno de cada tipo seleccionado
        contrasena = []
        if incluir_mayus:
            contrasena.append(random.choice(string.ascii_uppercase))
        if incluir_minus:
            contrasena.append(random.choice(string.ascii_lowercase))
        if incluir_numeros:
            contrasena.append(random.choice(string.digits))
        if incluir_especiales:
            contrasena.append(random.choice("!@#$%^&*()_+-=[]{}|;:,.<>?"))
        
        # Completar el resto
        resto = ''.join(random.choice(caracteres) for _ in range(longitud - len(contrasena)))
        contrasena.extend(resto)
        
        # Mezclar
        random.shuffle(contrasena)
        
        return ''.join(contrasena)
    
    @staticmethod
    def generar_multiples(cantidad, longitud, **kwargs):
        contrasenas = []
        for _ in range(cantidad):
            contrasenas.append(PasswordGenerator.generar(longitud, **kwargs))
        return contrasenas
    
    @staticmethod
    def validar(contrasena):
        if len(contrasena) < 8:
            return False, "Longitud mínima 8 caracteres"
        
        tiene_mayus = any(c.isupper() for c in contrasena)
        tiene_minus = any(c.islower() for c in contrasena)
        tiene_num = any(c.isdigit() for c in contrasena)
        tiene_esp = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in contrasena)
        
        if not tiene_mayus:
            return False, "Falta al menos una mayúscula"
        if not tiene_minus:
            return False, "Falta al menos una minúscula"
        if not tiene_num:
            return False, "Falta al menos un número"
        if not tiene_esp:
            return False, "Falta al menos un carácter especial"
        
        return True, "Contraseña segura"