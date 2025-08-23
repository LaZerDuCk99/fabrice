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

    menubar = tk.Menu(root)

    # Fichier
    fichier_menu = tk.Menu(menubar, tearoff=0)
    fichier_menu.add_command(label="Déconnexion", command=lambda: (root.destroy(), __import__('login').login_window()))
    fichier_menu.add_separator()
    fichier_menu.add_command(label="Quitter", command=root.quit)
    menubar.add_cascade(label="Fichier", menu=fichier_menu)

    # Gestion
    gestion_menu = tk.Menu(menubar, tearoff=0)
    gestion_menu.add_command(label="Inventaire", command=inventaire.open_window)
    gestion_menu.add_command(label="Entrées", command=entrees.open_window)
    gestion_menu.add_command(label="Sorties", command=sorties.open_window)
    menubar.add_cascade(label="Gestion", menu=gestion_menu)

    # Référentiels
    ref_menu = tk.Menu(menubar, tearoff=0)
    ref_menu.add_command(label="Techniciens", command=techniciens.open_window)
    ref_menu.add_command(label="Fournisseurs", command=fournisseurs.open_window)
    ref_menu.add_command(label="Catégories", command=categories.open_window)
    menubar.add_cascade(label="Référentiels", menu=ref_menu)

    # Administration
    if role == "admin":
        admin_menu = tk.Menu(menubar, tearoff=0)
        admin_menu.add_command(label="Utilisateurs", command=utilisateurs.open_window)
        admin_menu.add_command(label="Paramètres", command=parametres.open_window)
        admin_menu.add_separator()
        admin_menu.add_command(label="Outils d'administration", command=admin_tools.open_window)
        menubar.add_cascade(label="Administration", menu=admin_menu)

    # Stats
    stats_menu = tk.Menu(menubar, tearoff=0)
    stats_menu.add_command(label="Statistiques", command=stats.open_window)
    menubar.add_cascade(label="Statistiques", menu=stats_menu)

    # Aide
    aide_menu = tk.Menu(menubar, tearoff=0)
    aide_menu.add_command(label="Guide utilisateur", command=aide.open_window)
    aide_menu.add_separator()
    aide_menu.add_command(label="À propos", command=show_about)
    menubar.add_cascade(label="Aide", menu=aide_menu)

    root.config(menu=menubar)
    root.mainloop()

if __name__ == "__main__":
    init_db()
    import login
    login.login_window()
