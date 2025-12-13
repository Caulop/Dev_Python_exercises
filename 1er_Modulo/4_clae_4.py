#Clase 4 Refuerzo de Tipos, Expresiones y Validaciones C5M1


"""Clasificador de temperatura:
Necesitamos desarrollar un programa que solicite al usuario una temperatura (en grados Celsius) y mostrar un mensaje dependiendo del rango:

Menor a 0 → “Hace mucho frío”

Entre 0 y 20 → “Clima frío”

Entre 21 y 30 → “Clima agradable”

Mayor a 30 → “Hace calor”"""

temperatura =int(input ("Ingrese la Temperatura:"))

if temperatura < 0 :
    print("hace mucho frio")
elif temperatura <= 20:
    print("El clima es frio")
elif temperatura <= 30:
    print("El clima es agradable")
else:
    print("La temperatura es terrible")
print("")
    
#programa que permite validar si una persona es mayor de eda o  no 

edad = int(input("Por favor, ingrese su edad:"))
if edad < 18:
    print("Usted es menor de edad")
else:
    print("Ustes es un adulto")
    
print("")

    
"""Ejercicios:

1. Número positivo, negativo o cero

Descripción: Solicitar un número e indicar si es positivo, negativo o cero.

2. Clasificador de notas**

Descripción:
El usuario ingresa una nota de 0 a 100. Mostrar el nivel académico según el puntaje.

| Rango | Mensaje     |
|------ |-------------|
| 90-100 | Excelente  |
| 70-89  | Aprobado   |
| 0-69   | Reprobado """
print("")
print("*************************************")
print("*************************************")
print("**************   Nota  **************")
print("*************************************")
print("*************************************")

nota = int (input("ingresar el numer, de 0 a 100:"))
if nota >= 90:
    print("Exelente")
elif nota >=89:
    print("aprobado")
elif nota <= 69:
    print("Reprobado")
    # comment: 