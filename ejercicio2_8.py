filas = int(input("Ingrese el número de filas: "))
for i in range(1, filas + 1):
    for j in range(i):
        print("*", end="")
    print()