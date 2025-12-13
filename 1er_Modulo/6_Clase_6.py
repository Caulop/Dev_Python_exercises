"""Clase 6: Resolución de problemas con lógica y estructuras de control C5M1"""

"""contador = 1

while contador <= 5:
    print("contador", contador)
    contador += 1

print("Fin de el ciclo")"""

# PERMITIR UN NUMERO POSITIVO POR TECLADO Y ESCRIBIR "SALIR DE LA APP"

"""palabra = ""

while palabra != "salir":
    palabra = input("ingrese una palabra:, (salir... para finalizar)")
    print(f"Escribio la palabra => {palabra}")
    
print("finalizo el programa")"""

# MENU POR CONSOLA
"""
opcion = ""

print("******** Menu por consola *********")
print("Opcion 1: saludar")
print("Opcion 2: mensaje")
print("Opcion 3: salir")

while True:
    opcion = input("Ingrese la opcion (1-3): ")
    
    if opcion == "1":
        print("Hola, Jesus es el camino y verdad")
    elif opcion == "2":
        print("Jesus lo ama")
    elif opcion == "3":
        print("Salio pero Jesu te sigue Amando")
        break  """
    
    # SUMA ACUMULADA DE NUMEROS: SE SOLICITAN NUMEROS AL USUARIO Y ACUMULA SU SUMA HASTA QUE ECRIBA 0
    
suma = 0
numero = int (input ("Ingrese un numero (0 para salir) "))

while numero != 0:
    suma += numero
    numero = int (input("Ingresa otro numero (0 para salir)"))
print(f"La suma total es => {suma}")