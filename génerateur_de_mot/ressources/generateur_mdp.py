import tkinter as tk
import tkinter.font as font
from tkinter import ttk
from tkinter import messagebox
import random
import string
import winsound
import os

from ressources.Sauvegarde import Gestionnaire_de_sauvegarde
from ressources.interface_historique import Historique_de_mdp
from ressources.parametre_page import Parametre
from ressources.donnés.donnes import *


class Interface:
    def __init__(self, root,fichier_mdp,fichier_cle):
        self.root = root
        self.fichier_cle= fichier_cle
        self.save = Gestionnaire_de_sauvegarde(root, fichier_mdp, self.fichier_cle)
        self.root.title("Générateur de mot de passe")
        self.root.geometry("400x420")
        self.is_first_time= True

        self.longueur = tk.IntVar(value=12)
        self.frame= tk.Frame(root ,width=30 ,bg= "lightgrey")
        self.frame_main= tk.Frame(root)

        self.font_souligne = font.Font(family="Arial", size=18, underline=True)
       

        self.label_titre = tk.Label(root, text="Générateur de mot de passe", font=self.font_souligne)
        self.label = tk.Label(root, text="Votre mot de passe généré :", font=("Arial", 12))
        self.mot_de_passe = tk.Label(self.frame, text="", font=("Arial", 16), bg="lightgrey", width=50)

        self.label_site = tk.Label(root, text="Saisir site associé :", font=("Arial", 12), cursor="hand2")
        self.entry_site = tk.Entry(root, font=("Arial", 12), width=30)

        self.label_identifiant = tk.Label(root, text="Saisir identifiant :", font=("Arial", 12))
        self.entry_identifiant = tk.Entry(root, font=("Arial", 12), width=30)

        self.mdp_label = tk.Label(root, text="Mot de passe : ")
        self.mdp = tk.Entry(root, width=30)

        self.longueur_label = tk.Label(root, text="Longueur du mot de passe :",font=("Arial",12))
        self.longueur_slider = tk.Scale(root, from_=8, to=50, orient="horizontal", variable=self.longueur)

        self.bouton_genere = ttk.Button(self.frame, text="Générer", command=self.generateurs)
        self.bouton_copier = ttk.Button(self.frame_main, text="Copier", command=self.copier_mot_de_passe)
        self.bouton_hist = ttk.Button(self.frame_main, text="Historique", command=self.afficher_historique)
        self.bouton_sauvegarder = ttk.Button(self.frame_main, text="Sauvegarder", command=self.sauvegarder_mot_de_passe)
        self.bouton_copier = ttk.Button(self.frame_main, text="Copier", command=self.copier_mot_de_passe)
      
  
        self.label_titre.pack(pady=2)

        self.longueur_label.pack(pady=2)
        self.longueur_slider.pack(pady=5)


        self.label_site.pack(pady=5)
        self.entry_site.pack(pady=5)

        self.label_identifiant.pack(pady=5)
        self.entry_identifiant.pack(pady=5)

  
        self.label.pack(pady=5)
        self.mot_de_passe.pack(pady=5)

        self.frame.pack(padx=2)
        self.frame_main.pack(side="left")
        self.bouton_genere.pack(padx=2)
      
        self.bouton_sauvegarder.pack(side=tk.LEFT,padx=2)
        self.bouton_hist.pack(side=tk.LEFT,padx=2)
        self.bouton_copier.pack(side=tk.LEFT,padx=2)
  

        self.options = ["site", "application", "service", "logiciel"]
        self.options_choisi= None
        self.changer_label('site')
        self.menu = tk.Menu(root, tearoff=0)
        for option in self.options:
            self.menu.add_command(label=option, command=lambda opt=option: self.changer_label(opt))
        self.label_site.bind("<Button-1>", self.afficher_menu)

    def generateurs(self):

        longueur= self.longueur.get()
        mdp= ''.join(random.choices(string.ascii_letters+string.digits+string.punctuation,k=longueur))
        self.mot_de_passe.config(text=mdp)

    def copier_mot_de_passe(self):
        mdp= self.mot_de_passe.cget("text")

        if not mdp :
            winsound.MessageBeep(winsound.MB_ICONHAND)
        else:
            self.root.clipboard_clear()
            self.root.clipboard_append(mdp)
            self.root.update()
            print("Mot de passe copié dans le presse-papier")

    def enregistrer_mot_de_passe(self):
        mdp_entree = self.mot_de_passe.cget("text")

        self.root.clipboard_clear()
        self.root.clipboard_append(mdp_entree)
        self.root.update()

        self.mdp.delete(0, tk.END)
        self.mdp.insert(0, mdp_entree)
    
    def afficher_historique(self):
        self.signaler_pas_cle()
        historique = tk.Toplevel(self.root)
        hist_de_mdp = Historique_de_mdp(historique, self.save)
        
        self.root.mainloop()
    
    def sauvegarder_mot_de_passe(self):
        self.signaler_pas_cle()
        self.enregistrer_mot_de_passe()
        site = self.entry_site.get().strip()
        type=  f'{self.options_choisi}:{self.entry_site.get().strip()}'
        identifiant = self.entry_identifiant.get().strip()
        mot_de_passe = self.mdp.get().strip()
        site_decoup = site.split(".")


        if self.options_choisi == "site":
            if site and identifiant and mot_de_passe and len(site_decoup) == 3 and site_decoup[0] == "www" and site_decoup[2] in tlds:
                self.save.sauvegarder_mdp(type, identifiant, mot_de_passe)
                self.entry_site.delete(0, tk.END)
                self.entry_identifiant.delete(0, tk.END)
                self.mdp.delete(0, tk.END)
            else:
                winsound.MessageBeep(winsound.MB_ICONHAND)
                messagebox.showwarning(
                "Site incorrect",
                "Veuillez entrée un site correct ou changer de type\n")
        elif not identifiant or not mot_de_passe:
            winsound.MessageBeep(winsound.MB_ICONHAND)
        else:
            self.save.sauvegarder_mdp(type, identifiant, mot_de_passe)
            self.entry_site.delete(0, tk.END)
            self.entry_identifiant.delete(0, tk.END)
            self.mdp.delete(0, tk.END)

    def changer_label(self,nouveau_texte):
        self.label_site.config(text=f"Saisir {nouveau_texte} associé :")
        self.options_choisi= nouveau_texte
        return nouveau_texte

    def afficher_menu(self,event):
        self.menu.post(event.x_root, event.y_root)

    def signaler_pas_cle(self):
        if not self.fichier_cle or not os.path.exists(self.fichier_cle):  # Vérifie si le fichier existe
            result = messagebox.askyesno(
                "Clé manquante",
                "Le fichier de clé est introuvable.\n"
                "Voulez-vous en créer un par défaut ?")
            if not result:
                self.root.destroy()
            
            self.is_first_time= False







