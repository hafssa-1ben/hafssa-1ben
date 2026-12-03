import random

print("===== JEU DE DEVINETTE =====")

nombre_secret = random.randint(1, 10)
essai = 0

while True:

    choix = int(input("Devinez un nombre entre 1 et 10 : "))
    essai += 1

    if choix == nombre_secret:
        print("Bravo ! Vous avez trouve le bon nombre.")
        print("Nombre d'essais :", essai)
        break

    elif choix < nombre_secret:
        print("Trop petit ! Essayez encore.")

    else:
        print("Trop grand ! Essayez encore.")
