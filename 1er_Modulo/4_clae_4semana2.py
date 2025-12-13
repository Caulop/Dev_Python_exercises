#Clase 4 Refuerzo de Tipos, Expresiones y Validaciones C5M1

numero_uno = int (input("Ingrese un numero:"))
numero_dos = int (input("Ingrese otro numero:"))

print("Por favor, ingrese el operador de la calculadora: +, -, *, /")
opcion = input ("Seleccione un operador")

#ciclos condicionales: if, elif, else
if opcion == "+":
    print(f"El resulatado de la suma es = {numero_uno + numero_dos}")
if opcion == "-":
    print(f"El resulatado de la resta es = {numero_uno - numero_dos}")
if opcion == "*":
    print(f"El resulatado de la multiplicacion es = {numero_uno * numero_dos}")
if opcion == "/":
    print(f"El resulatado de la division es = {numero_uno / numero_dos}")
else:
    print ("El signo ingresado no es valido")
    
    #if anidado
    if opcion == "+":
        print(f"El resulatado de la suma es = {numero_uno + numero_dos}")
    else:
        if opcion == "-":
            print(f"El resulatado de la resta es = {numero_uno - numero_dos}")
        else:
            if opcion == "*":
             print(f"El resulatado de la multiplicacion es = {numero_uno * numero_dos}")
            else:
                if opcion == "/":
                    print(f"El resulatado de la division es = {numero_uno / numero_dos}")
                else:
                    print ("El signo ingresado no es valido")