#Clase 5: Estructuras de Control de Flujo (Condicionales y Bucles) C5M1
"""numero = 1
while numero < 5:
    print("Hello")
    numero = numero +1
    break"""
"""    
while True:
    entrada = input("Ingrese la hora (0-23):")
    
    if entrada.isdigit():
        hora = int(entrada)
        if hora >= 0 and hora <=23:
            break
    else:
        print("Error. la hora debe estar entre 0 y 23.")
        
    if hora >= 0 and hora < 12:
        print(" Estamos en la mañana")
    elif hora >= 12 and hora < 18:
        print("Estamos en el horario de la tarde")
    elif hora >= 18 and hora <= 23:
        print("Estamos en el horario de la noche")
"""
"""### *6. Calculadora de descuentos**

**Descripción:**
El usuario ingresa el valor de una compra.
Aplicar descuentos según la tabla:

| Monto        | Descuento |
| ------------ | --------- |
| ≥ 500000     | 20%       |
| 200000–499999| 10%       |
| < 200000     | 0%        |"""

"""compra = float(input("Ingrese el valor de su compra:"))
if compra >= 50000:
    descuento = 0.20
elif compra >= 200000 and compra < 50000:
    descuento = 0.10
else:
    descuento = 0.0

valor_final = compra * (1 - descuento)
print(f"EL descuento aplicado es {descuento * 100:.0f}% ")
print(f"Total a apagar:${valor_final}:,.2f")
"""

"""### Evaluador de presión arterial**

**Descripción:**
Ingresar la presión sistólica y diastólica, y clasificar el resultado.

| Condición                        | Mensaje |
| -------------------------------- | ------- |
| Sistólica < 90 o Diastólica < 60 | Baja    |
| Sistólica ≤ 120 y Diastólica ≤ 80| Normal  |
| Sistólica > 120 o Diastólica > 80| Alta    |"""