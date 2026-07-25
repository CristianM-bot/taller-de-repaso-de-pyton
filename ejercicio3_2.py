lista = [0] * (10)

for i in range(0, 9 + 1, 1):
    print("ingrese el numero:" + str(i + 1))
    lista[i] = int(input())
suma = 0
mayor = lista[0]
menor = lista[0]
for i in range(0, 9 + 1, 1):
    suma = suma + lista[i]
    if lista[i] > mayor:
        mayor = lista[i]
    if lista[i] < menor:
        menor = lista[i]
promedio = float(suma) / 10
cantidad = 0
for i in range(0, 9 + 1, 1):
    if lista[i] > promedio:
        cantidad = cantidad + 1
print("El número mayor es: " + str(mayor))
print("El número menor es: " + str(menor))
print("El promedio es: " + str(promedio))
print("Números que superan el promedio: " + str(cantidad))
