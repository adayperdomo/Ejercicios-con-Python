# Escribir un programa en el que se pregunte al usuario por una frase y una letra, y muestre por pantalla el número de veces que aparece la letra de la frase

fra = str(input("Escribe una frase: "))
let = str(input("Escribe una letra: "))

contador = fra.count(let)

invert = fra[::-1]

print("La letra" , let, "aparece", contador, "veces")

print("Frase invertida: ", invert)