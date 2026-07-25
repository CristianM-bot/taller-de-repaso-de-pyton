def contarPalabras(texto):
    if len(texto) == 0:
        palabras = 0
    else:
        palabras = 1
        for i in range(0, len(texto) - 1 + 1, 1):
            if texto[i] == " ":
                palabras = palabras + 1
    
    return palabras

def contarVocales(texto):
    cant = 0
    for i in range(0, len(texto) - 1 + 1, 1):
        letra = texto[i]
        if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u" or letra == "A" or letra == "E" or letra == "I" or letra == "O" or letra == "U":
            cant = cant + 1
    
    return cant

def esPalindromo(texto):
    reves = invertirCadena(texto)
    if texto == reves:
        resultado = True
    else:
        resultado = False
    
    return resultado

def invertirCadena(texto):
    cadenaInvertida = ""
    for i in range(len(texto) - 1, 0 - 1, -1):
        cadenaInvertida = cadenaInvertida + texto[i]
    
    return cadenaInvertida

# Main
print("Ingrese una palabra o frase")
frase = input()
print("Vocales: " + str(contarVocales(frase)))
print("Palabras: " + str(contarPalabras(frase)))
print("Invertida: " + invertirCadena(frase))
print("¿Es palíndromo?: " + str(esPalindromo(frase)))
