inv = float(input("Inserte una cantidad a invertir: "))
inte = float(input("Inserte el interés anual: "))
ano = float(input("Inserte el número de años: "))

total = inv*(1 + inte)**ano

print("Capital obtenido en la inversión: ", total)