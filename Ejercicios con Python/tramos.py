rent = float(input("¿Cuál es su renta anual?"))

if rent < 10000:
    print("Le corresponde un impositivo del 5%")

elif rent >= 10000 and rent < 20000:
    print("Le corresponde un impositivo del 15%")

elif rent >= 20000 and rent < 35000:
    print("Le corresponde un impositivo del 20%")

elif rent >= 35000 and rent <= 60000:
    print("Le corresponde un impositivo del 30%")

elif rent > 60000:
    print("Le corresponde un impositivo del 45%")
