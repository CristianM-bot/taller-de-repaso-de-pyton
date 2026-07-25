def buscar(lista, valor):
    posicion = -1
    for i in range(0, 7 + 1, 1):
        if lista[i] == valor:
            posicion = 1
            i = 7
    
    return posicion

def buscarTodos(lista, valor):
    coincidencias = 0
    for i in range(0, 7 + 1, 1):
        if lista[i] == valor:
            print("Valor encontrado en la posición: " + str(i))
            coincidencias = coincidencias + 1
    if coincidencias == 0:
        print("El valor no se encuentra en la lista.")

# Main
listaOriginal = [0] * (8)

for i in range(0, 7 + 1, 1):
    print("digite un numero")
    listaOriginal[i] = int(input())
print("Ingrese el número que desea buscar en la lista:")
numerobuscado = int(input())
resultadobusqueda = buscar(listaOriginal, numerobuscado)
print("Resultado de la primera coincidencia (Índice o -1): " + str(resultadobusqueda))
buscarTodos(listaOriginal, numerobuscado)
