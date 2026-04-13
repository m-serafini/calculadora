# -------------------------------------------
# BLOQUE DE OPERACIONES MATEMÁTICAS:
# -------------------------------------------

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        # Devuelvo un mensaje de error específico que puedo validar en mis pruebas
        return "Error: División por cero"