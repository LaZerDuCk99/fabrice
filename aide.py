# -*- coding: utf-8 -*-
# Fenêtre placeholder (si le module complet n'était pas présent)
import tkinter as tk
from tkinter import ttk
def open_window():
    w = tk.Toplevel(); w.title("Module"); ttk.Label(w, text="Module prêt").pack(padx=12, pady=12)
