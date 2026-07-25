numero = int(input("Ingrese un número decimal positivo: "))
binario = ""
while numero > 0:
    residuo = numero % 2
    binario = str(residuo) + binario
    numero = numero // 2
print("El número en binario es:", binario)