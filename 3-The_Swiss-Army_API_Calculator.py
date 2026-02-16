import math

def swiss_army_calculator(operacion: str, n1: int, n2: int = 0):
    
    operacion = operacion.lower().strip()
    
    try:
        # --- Operaciones Aritméticas Estándar ---
        if operacion == "suma":
            return {"resultado": n1 + n2}
        
        elif operacion == "resta":
            return {"resultado": n1 - n2}
        
        elif operacion == "mult":
            return {"resultado": n1 * n2}
        
        elif operacion == "div":
            if n2 == 0:
                raise ValueError("División por cero no permitida.")
            return {"resultado": n1 / n2}

        # --- Operaciones Avanzadas ---
        
        elif operacion == "fibonacci":
            # n1 será la cantidad de términos a generar
            if n1 <= 0: return {"resultado": []}
            
            fib_sequence = []
            a, b = 0, 1
            for _ in range(n1):
                fib_sequence.append(a)
                a, b = b, a + b
            return {"resultado": fib_sequence}

        elif operacion == "bases":
            # Convierte n1 a binario y hexadecimal
            return {
                "decimal": n1,
                "binario": bin(n1),      # Formato: 0b...
                "hexadecimal": hex(n1)   # Formato: 0x...
            }

        else:
            return {"error": "Operación no soportada."}

    except Exception as e:
        return {"error": str(e)}

# --- Simulación de Endpoints ---
if __name__ == "__main__":
    print(f"Suma (10, 5): {swiss_army_calculator('suma', 10, 5)}")
    print(f"Fibonacci (8): {swiss_army_calculator('fibonacci', 8)}")
    print(f"Bases (255):   {swiss_army_calculator('bases', 255)}")
    print(f"Error Div:     {swiss_army_calculator('div', 10, 0)}")