comp = str(input("Inserte los productos separados por comas: "))

comas = comp.split(',')

for producto in comas:
    print(producto.strip())
