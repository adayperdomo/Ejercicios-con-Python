aho = float(input("Inserte una cantidad de ahorros: "))

aho1 = aho * (0.04/365)
aho2 = aho1 * (0.04/365)
aho3 = aho2 * (0.04/365)

ahoTot1 = aho + aho1
ahoTot2 = ahoTot1 + aho2
ahoTot3 = ahoTot2 + aho3

print("Cantidad de ahorros tras el primer año:", f'{ahoTot1:.2f}', "Cantidad de ahorros tras el segundo año:", f'{ahoTot2:.2f}', "Cantidad de ahorros tras el tercer año:", f'{ahoTot3:.2f}')