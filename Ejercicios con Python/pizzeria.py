piz = str(input("¿Quiere una pizza vegetariana o no?: "))

if piz == "si":
    ingrV = str(input(("Elige un ingrediente: Pimiento y tofu: ")))
    
    print("Has elegido la pizza vegetariana con los ingredientes: tomate, mozzarella, ", ingrV)

elif piz == "no":
    ingrN = str(input(("Elige un ingrediente: Peperoni, Jamón y Salmón:")))

    print("Has elegido la pizza normal con los ingredientes: tomate, mozzarella y ", ingrN)

else:
    print("Elige una opción correcta")