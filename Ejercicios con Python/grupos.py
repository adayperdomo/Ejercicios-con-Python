import string

sex = str(input("Indique su sexo (M) Masculino (F) Femenino: "))
nom = str(input("Escriba su nombre: "))

sexP = sex[0]
nomP = nom[0]

abecedario = list(string.ascii_lowercase)

if sexP == "M" and sexP == "f":
    print("A")

print(abecedario)
