def filtrarPares(listaOriginal):
    for i in range(0, 7 + 1, 1):
        if abs(listaOriginal[i]) % 2 == 0:
            print("Par encontrado: " + str(listaOriginal[i]))

def filtrarPositivos(listaOriginal):
    for i in range(0, 7 + 1, 1):
        if listaOriginal[i] >= 0:
            print("Positivo encontrado: " + str(listaOriginal[i]))

def invertirLista(listaOriginal, listaInvertida):
    for i in range(0, 7 + 1, 1):
        listaInvertida[7 - i] = listaOriginal[i]

# Main
listaOriginal = [0] * (8)
listaInvertida = [0] * (8)

for i in range(0, 7 + 1, 1):
    print("Ingrese un numero")
    listaOriginal[i] = int(input())
filtrarPares(listaOriginal)
filtrarPositivos(listaOriginal)
invertirLista(listaOriginal, listaInvertida)
for i in range(0, 7 + 1, 1):
    print(listaInvertida[i])