def decimal_a_binario(n: int) -> str:
    """Convierte un decimal a binario mediante divisiones sucesivas por 2."""
    if n == 0: return "0"
    
    bits = ""
    numero = n
    while numero > 0:
        residuo = numero % 2
        bits = str(residuo) + bits  # El residuo va al inicio (orden inverso)
        numero //= 2                # División entera
    return bits

def decimal_a_hexadecimal(n: int) -> str:
    """Convierte un decimal a hexadecimal mediante divisiones sucesivas por 16."""
    if n == 0: return "0"
    
    # Mapeo de valores mayores a 9 para el sistema hexadecimal
    digitos_hex = "0123456789ABCDEF"
    hex_res = ""
    numero = n
    
    while numero > 0:
        residuo = numero % 16
        hex_res = digitos_hex[residuo] + hex_res
        numero //= 16
    return hex_res

# --- Pruebas de Integración ---
def protocol_converter(valor_decimal: int):
    print(f"--- Protocol Data Report for: {valor_decimal} ---")
    print(f"Binario (Manual): {decimal_a_binario(valor_decimal)}")
    print(f"Hex     (Manual): {decimal_a_hexadecimal(valor_decimal)}")
    
    # Validación profesional con funciones nativas (solo para auditoría)
    assert decimal_a_binario(valor_decimal) == bin(valor_decimal)[2:]
    assert decimal_a_hexadecimal(valor_decimal).upper() == hex(valor_decimal)[2:].upper()
    print("Estado: Validación Exitosa ✅")

if __name__ == "__main__":
    protocol_converter(255)  # Caso típico FF
    print()
    protocol_converter(1024) # Caso potencia de 2