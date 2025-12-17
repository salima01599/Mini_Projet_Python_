#from SQLite import SQLiteDB
from MYSQL import MySQLDB  # Active si tu veux tester MySQL

def menu():
    print("\n=== MENU ===")
    print("1. Ajouter produit")
    print("2. Ajouter client")
    print("3. Lister produits")
    print("4. Lister clients")
    print("5. Rechercher client par email")
    print("6. Modifier prix produit")
    print("0. Quitter")

# Choisir le type de base
#dao = SQLiteDB()   # change en MySQLDB() pour tester MySQL
dao = MySQLDB()
while True:
    menu()
    choix = input("Choix : ")

    if choix == "1":
        nom = input("Nom produit : ")
        prix = float(input("Prix : "))
        dao.ajouter_produit(nom, prix)

    elif choix == "2":
        nom = input("Nom client : ")
        email = input("Email : ")
        dao.ajouter_client(nom, email)

    elif choix == "3":
        for p in dao.lister_produits():
            print(p)

    elif choix == "4":
        for c in dao.lister_clients():
            print(c)

    elif choix == "5":
        email = input("Email : ")
        client = dao.rechercher_client_email(email)
        print(client or "Aucun client trouvé")

    elif choix == "6":
        id_p = int(input("ID produit : "))
        nouveau_prix = float(input("Nouveau prix : "))
        dao.modifier_prix(id_p, nouveau_prix)

    elif choix == "0":
        break

    else:
        print("Choix invalide.")
