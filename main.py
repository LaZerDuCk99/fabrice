# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox
from db import init_db
import inventaire, entrees, sorties, techniciens, fournisseurs, categories, stats, parametres, utilisateurs, aide, admin_tools

APP_VERSION = "1.0.0"
APP_AUTOR = "Programmations"
APP_CONTACT = "support@example.com"

def show_about():
    message = (
        f"Gestion de Stock Pro\n"
        f"Version : {APP_VERSION}\n"
        f"Auteur  : {APP_AUTOR}\n"
        f"Contact : {APP_CONTACT}\n\n"
        "Application de gestion de stock avec authentification, rôles,\n"
        "CRUD complet, statistiques et aide intégrée."
    )
    messagebox.showinfo("À propos", message)

def launch_app(role):
    root = tk.Tk()
    root.title("Gestion de Stock Pro")

    menu_frame = tk.Frame(root, padx=10, pady=10)
    menu_frame.pack(side="left", fill="y")

    buttons = [
        ("Inventaire", inventaire.open_window),
        ("Entrées", entrees.open_window),
        ("Sorties", sorties.open_window),
        ("Techniciens", techniciens.open_window),
        ("Fournisseurs", fournisseurs.open_window),
        ("Catégories", categories.open_window),
        ("Statistiques", stats.open_window),
    ]

    if role == "admin":
        buttons.extend([
            ("Utilisateurs", utilisateurs.open_window),
            ("Paramètres", parametres.open_window),
            ("Outils d'administration", admin_tools.open_window),
        ])

    buttons.extend([
        ("Guide utilisateur", aide.open_window),
        ("À propos", show_about),
        ("Déconnexion", lambda: (root.destroy(), __import__('login').login_window())),
        ("Quitter", root.quit),
    ])

    for text, command in buttons:
        tk.Button(menu_frame, text=text, command=command, width=25).pack(fill="x", pady=2)

    root.mainloop()

if __name__ == "__main__":
    init_db()
    import login
    login.login_window()
