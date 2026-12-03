bibliotheque = []

def ajouter_livre():
    titre = input("Titre du livre : ")
    auteur = input("Nom de l'auteur : ")

    livre = {
        "titre": titre,
        "auteur": auteur,
        "disponible": True
    }

    bibliotheque.append(livre)
    print("Livre ajouté avec succès !")


def afficher_livres():
    if not bibliotheque:
        print("La bibliothèque est vide.")
        return

    for i, livre in enumerate(bibliotheque, start=1):
        statut = "Disponible" if livre["disponible"] else "Emprunté"

        print(f"{i}. {livre['titre']} - {livre['auteur']} ({statut})")


def rechercher_livre():
    recherche = input("Titre à rechercher : ").lower()

    for livre in bibliotheque:
        if recherche in livre["titre"].lower():
            print(livre["titre"], "-", livre["auteur"])
            return

    print("Livre introuvable.")


def supprimer_livre():
    titre = input("Titre du livre à supprimer : ").lower()

    for livre in bibliotheque:
        if livre["titre"].lower() == titre:
            bibliotheque.remove(livre)
            print("Livre supprimé.")
            return

    print("Livre introuvable.")


def emprunter_livre():
    titre = input("Titre du livre à emprunter : ").lower()

    for livre in bibliotheque:
        if livre["titre"].lower() == titre:
            if livre["disponible"]:
                livre["disponible"] = False
                print("Emprunt effectué avec succès.")
            else:
                print("Ce livre est déjà emprunté.")
            return

    print("Livre introuvable.")


def retourner_livre():
    titre = input("Titre du livre à retourner : ").lower()

    for livre in bibliotheque:
        if livre["titre"].lower() == titre:
            if not livre["disponible"]:
                livre["disponible"] = True
                print("Livre retourné avec succès.")
            else:
                print("Ce livre est déjà disponible.")
            return

    print("Livre introuvable.")


while True:
    print("\n===== GESTION DE BIBLIOTHÈQUE =====")
    print("1. Ajouter un livre")
    print("2. Afficher les livres")
    print("3. Rechercher un livre")
    print("4. Supprimer un livre")
    print("5. Emprunter un livre")
    print("6. Retourner un livre")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_livre()
    elif choix == "2":
        afficher_livres()
    elif choix == "3":
        rechercher_livre()
    elif choix == "4":
        supprimer_livre()
    elif choix == "5":
        emprunter_livre()
    elif choix == "6":
        retourner_livre()
    elif choix == "0":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")
