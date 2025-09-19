#a)Introducir un array por consola que luego imprima uno a uno sus elementos.

array = (input("Introduce una cadena de números: "))

for lista in array:
    print(lista.split())

#b)La consola pregunte e imprima el número en concreto.

num = int(input("\n" "¿Qué numero desea imprimir?: "))

print(array[num])

