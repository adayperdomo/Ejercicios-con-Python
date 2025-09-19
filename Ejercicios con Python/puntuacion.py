punt = float(input("Idique su nivel de rendimiento (0.0 / 0.4 / 0.6 ···): "))

dine = 2400

if punt == 0.0:
    print("Inaceptable", punt * dine, "$")

elif punt == 0.4:
    print("Aceptable", punt * dine, "$")

elif punt >= 0.6:
    print("Meritorio", punt * dine, "$")