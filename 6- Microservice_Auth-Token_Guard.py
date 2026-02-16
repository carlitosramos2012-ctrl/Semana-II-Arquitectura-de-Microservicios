def validate_auth_token(token: str) -> bool:
    
    # Regla 1: Validación de longitud
    if len(token) <= 12:
        return False
    
    # Regla 2: Verificación de prefijo prohibido (Case-sensitive)
    # Nota: Se usa startswith() para una comparación de string eficiente.
    if token.startswith("TEST"):
        return False
    
    # Regla 3: Búsqueda de al menos un número
    # Usamos una bandera (flag) y un bucle con salida temprana (break).
    tiene_numero = False
    for caracter in token:
        if caracter.isdigit():
            tiene_numero = True
            break  # Optimización: Dejamos de buscar tras el primer hallazgo.
            
    return tiene_numero

# --- Suite de Pruebas de Seguridad ---
if __name__ == "__main__":
    tokens_a_probar = {
        "Valid_Token_2026!": True,      # Cumple todo
        "TEST_Short123": False,         # Empieza con TEST
        "NoDigitsHere_Secret": False,   # Sin números
        "Short123": False,              # Muy corto
        "TEST_Valid_But_Forbidden_99": False # Largo y con número, pero prefijo TEST
    }

    print(f"{'Token':<30} | {'Resultado':<10} | {'Estado'}")
    print("-" * 55)
    
    for tk, esperado in tokens_a_probar.items():
        resultado = validate_auth_token(tk)
        status = "PASSED ✅" if resultado == esperado else "FAILED ❌"
        print(f"{tk:<30} | {str(resultado):<10} | {status}")