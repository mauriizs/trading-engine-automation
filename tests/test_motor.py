import pytest
from src.motor_trading import evaluar_operacion

def test_operacion_compra_exitosa():
    # Caso Exitoso: Precio bajo, volumen alto y volatilidad normal. 

    # Resultado esperado: COMPRAR
    resultado = evaluar_operacion(precio = 78000, volumen = 150, volatilidad = 0.5)
    assert resultado == "COMPRAR"

def test_operacion_error_volumen():
    # Caso de Error: Se envía volumen 0 o negativo. 

    # Resultado esperado: Falla con ValueError
    with pytest.raises(ValueError, match = "El volumen debe ser mayor a cero."):
        evaluar_operacion(precio = 78000, volumen = 0, volatilidad = 0.5)

def test_operacion_caso_borde_volatilidad():
    # Caso Borde (Edge case): Volatilidad clavada en 0.8 (límite exacto). 

    # Como la regla rechaza si es estrictamente "> 0.8", el 0.8 debe dejar pasar la compra.
    resultado = evaluar_operacion(precio = 78000, volumen = 150, volatilidad = 0.8)
    assert resultado == "COMPRAR"

def test_operacion_rechazo_por_volatilidad():
    # Caso de Riesgo: Volatilidad muy alta. 

    # Resultado esperado: RECHAZADO
    resultado = evaluar_operacion(precio = 78000, volumen = 150, volatilidad = 0.85)
    assert resultado == "RECHAZADO (ALTO RIESGO)"

def test_operacion_esperar():
    # Caso por defecto: No se cumplen condiciones de compra ni de rechazo. 

    # Resultado esperado: ESPERAR
    resultado = evaluar_operacion(precio = 90000, volumen = 50, volatilidad = 0.5)
    assert resultado == "ESPERAR"
