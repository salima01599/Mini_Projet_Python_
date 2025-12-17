import mysql.connector
from produit import Produit
from client import Client

class MySQLDB:
    def __init__(self, host="localhost", user="root", password="", database="boutique"):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS produit(
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255),
                prix DOUBLE
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS client(
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255),
                email VARCHAR(255) UNIQUE
            )
        """)
        self.conn.commit()

    def ajouter_produit(self, nom, prix):
        self.cursor.execute("INSERT INTO produit(nom, prix) VALUES(%s, %s)", (nom, prix))
        self.conn.commit()

    def ajouter_client(self, nom, email):
        self.cursor.execute("INSERT INTO client(nom, email) VALUES(%s, %s)", (nom, email))
        self.conn.commit()

    def lister_produits(self):
        self.cursor.execute("SELECT * FROM produit")
        return [Produit(*row) for row in self.cursor.fetchall()]

    def lister_clients(self):
        self.cursor.execute("SELECT * FROM client")
        return [Client(*row) for row in self.cursor.fetchall()]

    def rechercher_client_email(self, email):
        self.cursor.execute("SELECT * FROM client WHERE email = %s", (email,))
        row = self.cursor.fetchone()
        return Client(*row) if row else None

    def modifier_prix(self, id_produit, nouveau_prix):
        self.cursor.execute("UPDATE produit SET prix = %s WHERE id = %s", (nouveau_prix, id_produit))
        self.conn.commit()
