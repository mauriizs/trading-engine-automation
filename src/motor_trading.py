def evaluar_operacion(precio, volumen, volatilidad):

    '''Evalúa si es conveniente realizar una operación de trading.'''

    # 1. Caso de Error: Validación de datos
    if volumen <= 0:
        raise ValueError("El volumen debe ser mayor a cero.")
        
    # 2. Caso de Riesgo: Filtro estricto por alta volatilidad
    if volatilidad > 0.8:
        return "RECHAZADO (ALTO RIESGO)"
        
    # 3. Caso Exitoso (Compra)
    if precio < 85000 and volumen > 100:
        return "COMPRAR"
        
    # 4. Caso por defecto (Retener)
    return "ESPERAR"