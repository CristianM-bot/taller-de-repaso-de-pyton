opcion = 0
while opcion != 6:
    print("\n===== MENÚ DE OPERACIONES =====")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Salir")
    opcion = int(input("Seleccione una opción: "))
    if opcion == 1:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        print("Resultado:", num1 + num2)
    elif opcion == 2:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        print("Resultado:", num1 - num2)
    elif opcion == 3:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        print("Resultado:", num1 * num2)
    elif opcion == 4:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        if num2 != 0:
            print("Resultado:", num1 / num2)
        else:
            print("Error: No se puede dividir entre cero.")
    elif opcion == 5:
        num1 = float(input("Ingrese la base: "))
        num2 = float(input("Ingrese el exponente: "))
        print("Resultado:", num1 ** num2)
    elif opcion == 6:
        print("Salir del programa.")
    else:
        print("Opción inválida.")