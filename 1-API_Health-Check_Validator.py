def validar_health_check(latencia: float, uso_cpu: float, estado_db: bool) -> bool:
 
    # Retornamos la evaluación directa de las tres condiciones
    return latencia < 200 and uso_cpu < 80 and estado_db

# --- Bloque de Pruebas (Simulación) ---
if __name__ == "__main__":
    
    # Escenario 1: Todo perfecto
    check_1 = validar_health_check(latencia=150, uso_cpu=45.5, estado_db=True)
    print(f"Servicio A (Ideal): {'Saludable' if check_1 else 'Crítico'}")

    # Escenario 2: Latencia alta (Bottleneck)
    check_2 = validar_health_check(latencia=350, uso_cpu=40, estado_db=True)
    print(f"Servicio B (Latencia Alta): {'Saludable' if check_2 else 'Crítico'}")

    # Escenario 3: DB caída
    check_3 = validar_health_check(latencia=100, uso_cpu=20, estado_db=False)
    print(f"Servicio C (Sin DB): {'Saludable' if check_3 else 'Crítico'}")