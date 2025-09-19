pro = str(input("Nombre del producto: "))
pre = float(input("Precio del producto: "))
num = int(input("Numero de unidades: "))

cost = pre*num

print(pro, f'{pre:.2f}', num, f'{cost:.2f}')