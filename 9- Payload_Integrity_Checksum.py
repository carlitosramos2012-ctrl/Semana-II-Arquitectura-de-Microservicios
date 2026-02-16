def verificar_integridad_payload(payload: str) -> bool:
    
    acumulador_ascii = 0
    
    # Iteramos sobre cada carácter del mensaje
    for caracter in payload:
        # ord() convierte el carácter a su representación entera (Unicode/ASCII)
        valor_numerico = ord(caracter)
        acumulador_ascii += valor_numerico
        
        # Log de depuración (opcional, para ver qué pasa internamente)
        # print(f"Char: {caracter} -> {valor_numerico}")

    # Verificamos paridad usando el operador módulo (%)
    es_par = (acumulador_ascii % 2) == 0
    
    # Retornamos el resultado booleano
    return es_par

# --- Simulación de Transmisión de Datos ---
if __name__ == "__main__":
    mensajes = [
        "API_OK",       # Caso 1
        "Data_123",     # Caso 2
        "System_X"      # Caso 3
    ]
    
    print(f"{'Payload':<15} | {'Checksum':<10} | {'Estado'}")
    print("-" * 45)
    
    for msg in mensajes:
        # Calculamos la suma manualmente solo para mostrarla en el print
        suma_debug = sum(ord(c) for c in msg)
        
        es_integro = verificar_integridad_payload(msg)
        estado = "ÍNTEGRO ✅" if es_integro else "CORRUPTO ⚠️"
        
        print(f"{msg:<15} | {suma_debug:<10} | {estado}")