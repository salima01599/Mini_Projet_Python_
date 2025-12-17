import sqlite3
from produit import Produit
from client import Client

class SQLiteDB:
    def __init__(self, db_path="boutique.db"):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS produit(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS client(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        self.conn.commit()

    def ajouter_produit(self, nom, prix):
        self.cursor.execute("INSERT INTO produit(nom, prix) VALUES(?, ?)", (nom, prix))
        self.conn.commit()

    def ajouter_client(self, nom, email):
        self.cursor.execute("INSERT INTO client(nom, email) VALUES(?, ?)", (nom, email))
        self.conn.commit()

    def lister_produits(self):
        self.cursor.execute("SELECT * FROM produit")
        return [Produit(*row) for row in self.cursor.fetchall()]

    def lister_clients(self):
        self.cursor.execute("SELECT * FROM client")
        return [Client(*row) for row in self.cursor.fetchall()]

    def rechercher_client_email(self, email):
        self.cursor.execute("SELECT * FROM client WHERE email = ?", (email,))
        row = self.cursor.fetchone()
        return Client(*row) if row else None

    def modifier_prix(self, id_produit, nouveau_prix):
        self.cursor.execute("UPDATE produit SET prix = ? WHERE id = ?", (nouveau_prix, id_produit))
        self.conn.commit()
