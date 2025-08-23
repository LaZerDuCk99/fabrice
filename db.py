# -*- coding: utf-8 -*-
# DB minimale (SQLite) + init + hash SHA256
import sqlite3, hashlib

def get_connection():
    return sqlite3.connect("stock.db")

def hash_password(p):
    return hashlib.sha256(p.encode("utf-8")).hexdigest()

def init_db():
    c = get_connection(); cur = c.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS articles(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL,
        categorie_id INTEGER,
        fournisseur_id INTEGER,
        quantite INTEGER DEFAULT 0,
        stock_min INTEGER DEFAULT 0
    )""" )
    cur.execute("""CREATE TABLE IF NOT EXISTS entrees(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        article_id INTEGER,
        fournisseur_id INTEGER,
        quantite INTEGER,
        date TEXT,
        prix_unitaire REAL,
        prix_total REAL,
        devise TEXT
    )""" )
    cur.execute("""CREATE TABLE IF NOT EXISTS sorties(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        article_id INTEGER,
        technicien_id INTEGER,
        quantite INTEGER,
        date TEXT,
        numero_gmao TEXT
    )""" )
    cur.execute("""CREATE TABLE IF NOT EXISTS techniciens(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL,
        fonction TEXT
    )""" )
    cur.execute("""CREATE TABLE IF NOT EXISTS fournisseurs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL
    )""" )
    cur.execute("""CREATE TABLE IF NOT EXISTS categories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL
    )""" )
    cur.execute("""CREATE TABLE IF NOT EXISTS parametres(
        cle TEXT PRIMARY KEY,
        valeur TEXT
    )""" )
    cur.execute("""CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT CHECK(role IN ('admin','user'))
    )""" )
    # seeds
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO users(username,password,role) VALUES(?,?,?)", ("admin", hash_password("admin"), "admin"))
        cur.execute("INSERT INTO users(username,password,role) VALUES(?,?,?)", ("user", hash_password("user"), "user"))
    c.commit(); c.close()
