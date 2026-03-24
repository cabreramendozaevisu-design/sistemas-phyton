# texto.py

def a_mayusculas(texto):
    return texto.upper()

def a_minusculas(texto):
    return texto.lower()

def quitar_espacios(texto):
    return texto.replace(" ", "")

def contar_palabras(texto):
    return len(texto.split())

def invertir_texto(texto):
    """Invierte el texto"""
    return texto[::-1]