import math

def verificar_proximidad_nodos(x1: float, y1: float, x2: float, y2: float) -> bool:
    
    # Aplicación del Teorema de Pitágoras (Distancia Euclidiana)
    # Distancia = sqrt( (x2-x1)^2 + (y2-y1)^2 )
    distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    
    # Umbral de proximidad definido por el requerimiento
    UMBRAL = 10.0
    
    return distancia < UMBRAL

# --- Pruebas de Latencia Física ---
if __name__ == "__main__":
    # Caso 1: Nodos cercanos
    nodo_a = (2, 3)
    nodo_b = (5, 7) # Distancia ~5.0
    print(f"Nodos {nodo_a} y {nodo_b} próximos: {verificar_proximidad_nodos(*nodo_a, *nodo_b)}")

    # Caso 2: Nodos lejanos
    nodo_c = (0, 0)
    nodo_d = (15, 20) # Distancia 25.0
    print(f"Nodos {nodo_c} y {nodo_d} próximos: {verificar_proximidad_nodos(*nodo_c, *nodo_d)}")