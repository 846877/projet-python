nombre_1 = input("Entrez un nombre : ")
nombre_2 = input("Entrez un deuxième nombre : ")

if nombre_1.isdigit() and nombre_2.isdigit():
    print(f"Le résultat est {int(nombre_1) + int(nombre_2)}")
else:
    print("Veuillez entrer un nombre valide")