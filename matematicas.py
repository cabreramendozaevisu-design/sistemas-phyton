# matematicas.py = modulo con funciones matemáticas y de saludo

def saludo(nombre):
    """Devuelve un saludo personalizado"""
    return f"Hola, {nombre}. Bienvenido a mi app Flask!"

def sumar(a, b):
    """Suma dos números"""
    return a + b

def restar(a, b):
    """Resta dos números"""
    return a - b
def multiplicar(a, b):
    """Multiplica dos números"""
    return a * b
def dividir(a, b):
    """Divide dos números, manejando división por cero"""
    if b == 0:
        return "Error: No se puede dividir por cero"
    return a / b
def potencia(a, b):
    """Eleva a a la potencia de b"""
    return a ** b