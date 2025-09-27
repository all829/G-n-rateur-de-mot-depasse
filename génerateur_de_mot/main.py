
from ressources.generateur_mdp import Interface
import tkinter as tk
import os



chemin_save = os.path.join("ressources", "save.keys")
chemin_cle = os.path.join("E:", "cle.keys")



root= tk.Tk()
app = Interface(root, chemin_save, chemin_cle)
root.mainloop()

