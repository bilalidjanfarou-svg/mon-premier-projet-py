print("=== Gestion des erreurs")

while True:

    print("\menu")
    print("1 - Ajouter un utilisateurs")
    print("2 - Afficher un utlisateurs")
    print("3 - Supprimer un utlisateur")
    print("4 - Qitter")

    choix = input("Fais ton choix :")

    if choix == "1":
        nom = input("Quelle est ton nom ?")

        try:
            age = int(input("Quelle est ton age ?"))
            if age >=18:
                status = "Majeur"
            else:
                status = "Mineur"
            with open("utilisateur.txt", "a", encoding="utf-8") as fichier:
                fichier.write(f"{nom} | {age} | {status}\n")
            print(f"utilisateur enrechistré {nom}, {age} ans, {status}")

        except ValueError:
            print("Erreur : l'age doit être un nombre")
    elif choix == "2":
        print("\n LISTE DES UTLISATEURS")
        try:
            with open("utilisateur.txt", "r", encoding="utf-8") as fichier:
                Contenu = fichier.readline()
                if Contenu:
                    for ligne in Contenu:
                        print(ligne.strip())
                else:
                    print("Aucun utilisateur enregistré")
        except FileNotFoundError:
            print("Aucun fichier trouver. Ajouter d'abord un utlisateur.")
    elif choix =="3":
        nom_supprimer = input("Entrer le nom a supprimer : ")
        trouve = False
        try:
            with open("utilisateur.txt", "r", encoding="utf-8") as fichier:
                lignes = fichier.readlines()
            with open("utilisateur.txt", "w", encoding="utf-8") as fichier:
                for ligne in lignes:
                    if not ligne.startswith(nom_supprimer + " |"):
                        fichier.write(ligne)
                else:
                    trouve = True
            if trouve:
                print(f"utilisateur '{nom_supprimer}' supprimer avec success.")
            else:
                print("utilisateur non trouvé.")
        except FileNotFoundError:
            print("Aucun fichier trouvé.")
    

    elif choix == "4":
        print("programme terminé.")
        break
    else:
        print("choix invalide, reéssaie.")

            