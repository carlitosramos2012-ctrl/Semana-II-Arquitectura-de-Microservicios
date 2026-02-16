from typing import List

def auditar_latencia(tiempos: List[float], umbral_critico: float) -> bool:
   
    # 1. Validación de datos de entrada
    if not tiempos:
        return False

    # 2. Cálculo del promedio
    # Promedio = Suma de elementos / Cantidad de elementos
    promedio = sum(tiempos) / len(tiempos)
    
    # 3. Evaluación de Condición 1: Promedio excede el umbral
    excede_promedio = promedio > umbral_critico
    
    # 4. Evaluación de Condición 2: Valor individual triplica el promedio (Outlier)
    # Se usa una "flag" (bandera) como pide la pista
    existe_pico_anomalo = False
    for t in tiempos:
        if t > (promedio * 3):
            existe_pico_anomalo = True
            break  # Optimización: si se encuentra uno, no hace falta seguir buscando
            
    # 5. Lógica de Alerta (OR lógico)
    return excede_promedio or existe_pico_anomalo

# --- Interfaz de Usuario Simulada ---
if __name__ == "__main__":
    try:
        # Simulación de datos capturados por un sensor
        datos_latencia = [120, 110, 130, 450, 115, 125] # El 450 es sospechoso
        
        print("--- Sistema de Auditoría de Latencia ---")
        user_umbral = float(input("Ingrese el Umbral Crítico de latencia (ms): "))
        
        hay_alerta = auditar_latencia(datos_latencia, user_umbral)
        
        print(f"\nResultados del Análisis:")
        print(f"Datos: {datos_latencia}")
        print(f"Promedio calculado: {sum(datos_latencia)/len(datos_latencia):.2f} ms")
        
        if hay_alerta:
            print("ESTADO: [ CRÍTICO ] 🚨 - Se requiere intervención inmediata.")
        else:
            print("ESTADO: [ NORMAL ] ✅ - El sistema opera bajo parámetros.")
            
    except ValueError:
        print("Error: Por favor, ingrese un valor numérico válido para el umbral.")