def get_rate_limit(user_type: str, is_maintenance: bool) -> int:
   
    # 1. Prioridad Máxima: Mantenimiento (Guard Clause)
    if is_maintenance:
        return 0

    # 2. Lógica de Negocio por Tipo de Usuario
    # Normalizamos el string para evitar errores por mayúsculas/minúsculas
    user_type = user_type.strip().capitalize()

    if user_type == "Premium":
        return 1000
    elif user_type == "Standard":
        return 100
    
    # Caso por defecto: Si el usuario no es reconocido, 
    # por seguridad aplicamos el límite más restrictivo.
    return 0

# --- Simulación de Middleware ---
if __name__ == "__main__":
    escenarios = [
        ("Premium", False),    # Caso ideal Premium
        ("Standard", False),   # Caso ideal Standard
        ("Premium", True),     # Mantenimiento activo
        ("Invitado", False)    # Usuario no registrado
    ]

    print(f"{'Usuario':<12} | {'Mantenimiento':<13} | {'Límite'}")
    print("-" * 40)
    for user, maint in escenarios:
        limit = get_rate_limit(user, maint)
        print(f"{user:<12} | {str(maint):<13} | {limit} req/s")