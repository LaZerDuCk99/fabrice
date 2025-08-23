# -*- coding: utf-8 -*-
# Écran de connexion basique (admin/user), mots de passe hachés
import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection, init_db, hash_password

def login_window():
    init_db()
    root = tk.Tk()
    root.title("Connexion")

    frm = ttk.Frame(root, padding=12)
    frm.grid(row=0, column=0)

    ttk.Label(frm, text="Nom d'utilisateur").grid(row=0, column=0, sticky="w", pady=4)
    ent_user = ttk.Entry(frm, width=24); ent_user.grid(row=0, column=1, pady=4)

    ttk.Label(frm, text="Mot de passe").grid(row=1, column=0, sticky="w", pady=4)
    ent_pass = ttk.Entry(frm, width=24, show="*"); ent_pass.grid(row=1, column=1, pady=4)

    def do_login():
        u, p = ent_user.get().strip(), ent_pass.get()
        if not u or not p:
            messagebox.showwarning("Validation", "Veuillez remplir les deux champs.")
            return
        c = get_connection(); cur = c.cursor()
        cur.execute("SELECT role, password FROM users WHERE username=?", (u,))
        row = cur.fetchone(); c.close()
        if not row or row[1] != hash_password(p):
            messagebox.showerror("Connexion", "Nom d'utilisateur ou mot de passe incorrect.")
            return
        role = row[0]
        root.destroy()
        import main
        main.launch_app(role)

    ttk.Button(frm, text="Se connecter", command=do_login).grid(row=2, column=0, columnspan=2, pady=(8,0))
    root.mainloop()
