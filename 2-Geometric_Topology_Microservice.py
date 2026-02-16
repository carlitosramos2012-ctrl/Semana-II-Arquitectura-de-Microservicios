import math

def clasificar_triangulo(a: float, b: float, c: float) -> str:
   
    # 1. Validación de Integridad Geométrica (Suma de ángulos)
    # Se usa math.isclose para evitar errores de precisión flotante.
    suma_angulos = a + b + c
    if not math.isclose(suma_angulos, 180.0, abs_tol=1e-9):
        return "Error: Zona inválida (La suma de ángulos no es 180°)"

    # Variables de estado
    es_rectangulo = any(math.isclose(angulo, 90.0) for angulo in [a, b, c])
    tipo_base = ""

    # 2. Clasificación Jerárquica (if-elif-else)
    if math.isclose(a, b) and math.isclose(b, c):
        tipo_base = "Equilátero"
    elif math.isclose(a, b) or math.isclose(a, c) or math.isclose(b, c):
        tipo_base = "Isósceles"
    else:
        tipo_base = "Escaleno"

    # 3. Construcción del resultado final
    if es_rectangulo:
        return f"{tipo_base} Rectángulo"
    
    return tipo_base

# --- Bloque de Pruebas ---
if __name__ == "__main__":
    zonas = [
        (60, 60, 60),       # Equilátero
        (90, 45, 45),       # Isósceles Rectángulo (Caso especial)
        (30, 60, 90),       # Escaleno Rectángulo
        (100, 40, 40),      # Isósceles Obtusángulo
        (50, 60, 70),       # Escaleno
        (90, 90, 90)        # Error
    ]

    print(f"{'Ángulos':<15} | {'Clasificación':<25}")
    print("-" * 40)
    for angs in zonas:
        resultado = clasificar_triangulo(*angs)
        print(f"{str(angs):<15} | {resultado}")