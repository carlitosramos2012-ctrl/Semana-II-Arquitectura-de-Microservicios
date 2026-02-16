import string

def validate_auth_token_v2(token: str) -> bool:
    
    # 1. Filtros Rápidos (Early Returns)
    # Primero se valida lo que es más barato en términos de CPU
    if len(token) <= 12:
        return False
    
    if token.startswith("TEST"):
        return False

    # 2. Análisis de Composición (Búsqueda por flags)
    tiene_numero = False
    tiene_especial = False
    
    # Se define el set de caracteres especiales profesionalmente
    caracteres_especiales = set(string.punctuation)
    
    for caracter in token:
        if caracter.isdigit():
            tiene_numero = True
        elif caracter in caracteres_especiales:
            tiene_especial = True
            
        # Si se encuentra ambos, no se necesita seguir recorriendo el string
        if tiene_numero and tiene_especial:
            break
            
    return tiene_numero and tiene_especial

# --- Pruebas de Calidad (QA) ---
if __name__ == "__main__":
    test_cases = [
        ("SecurePass2026!", True),   # Cumple todo
        ("SoloLetrasY123", False),   # Falta carácter especial
        ("TEST_Special#1", False),   # Empieza con TEST
        ("Short1!", False),          # Muy corto
        ("LargoPeroSinNum!", False)  # Falta número
    ]

    print(f"{'Token de Prueba':<25} | {'Resultado':<10}")
    print("-" * 40)
    for tk, esperado in test_cases:
        print(f"{tk:<25} | {'VÁLIDO ✅' if validate_auth_token_v2(tk) else 'RECHAZADO ❌'}")