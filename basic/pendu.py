import random

# 1. Liste de mots pour le jeu
mots = ["python", "ordinateur", "programmation", "clavier", "algorithme"]

def jouer_pendu():
    # Sélection du mot au hasard
    mot_a_deviner = random.choice(mots).lower()
    lettres_trouvees = []
    lettres_testees = []
    vies = 6

    print("--- BIENVENUE AU JEU DU PENDU ---")

    while vies > 0:
        # 2. Affichage du mot masqué
        affichage = ""
        for lettre in mot_a_deviner:
            if lettre in lettres_trouvees:
                affichage += lettre + " "
            else:
                affichage += "_ "
        
        print(f"\nMot : {affichage}")
        print(f"Vies restantes : {vies}")
        print(f"Lettres déjà essayées : {', '.join(lettres_testees)}")

        # 3. Entrée utilisateur
        proposee = input("Devine une lettre : ").lower()

        # Sécurité : vérifier que c'est bien une seule lettre
        if len(proposee) != 1 or not proposee.isalpha():
            print("Erreur : Tape une seule lettre valide.")
            continue

        if proposee in lettres_testees:
            print("Tu as déjà essayé cette lettre !")
            continue

        lettres_testees.append(proposee)

        # 4. Vérification
        if proposee in mot_a_deviner:
            print(f"Bien joué ! '{proposee}' est dans le mot.")
            lettres_trouvees.append(proposee)
        else:
            print(f"Raté ! '{proposee}' n'est pas là.")
            vies -= 1

        # 5. Condition de victoire
        if all(lettre in lettres_trouvees for lettre in mot_a_deviner):
            print(f"\nFélicitations ! Tu as trouvé le mot : {mot_a_deviner}")
            break
    else:
        print(f"\nDommage ! Tu es pendu. Le mot était : {mot_a_deviner}")

# Lancer le jeu
jouer_pendu()