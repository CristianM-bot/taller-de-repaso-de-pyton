for numero in range(1, 501):
    suma = 0
    for i in range(1, numero):
        if numero % i == 0:
            suma = suma + i
    if suma == numero:
        print(numero)
        