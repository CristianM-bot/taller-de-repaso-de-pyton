def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado = resultado * i
    return resultado
def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
def potencia(base, exp):
    return base ** exp
def es_par(n):
    if n % 2 == 0:
        return True
    else:
        return False
numero = int(input("Ingrese un número: "))
base = int(input("Ingrese la base: "))
exponente = int(input("Ingrese el exponente: "))
print("Factorial:", factorial(numero))
print("¿Es primo?:", es_primo(numero))
print("Potencia:", potencia(base, exponente))
print("¿Es par?:", es_par(numero))