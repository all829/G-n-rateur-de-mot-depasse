import tkinter as tk
import tkinter.font as font

class Parametre:
    def __init__(self, root):
        self.root = root
      
        self.root.title("Parametre")
        self.root.geometry("400x420")
        self.key_file_var = tk.StringVar(value="E:\cle.keys")
        self.password_file_var = tk.StringVar(value="save.txt")

        self.font_souligne = font.Font(family="Arial", size=18, underline=True)

        self.label_titre = tk.Label(root, text="Paramètre", font=self.font_souligne)

        self.label_cle = tk.Label(root, text="Saisir votre fichier de sauvegarde de clés:", font=("Arial", 12), cursor="hand2")
        self.entry_cle = tk.Entry(root, textvariable=self.key_file_var, width=30)

        self.label_mdp = tk.Label(root, text="Saisir votre fichier de sauvegarde de mot de passe :", font=("Arial", 12))
        self.entry_mdp = tk.Entry(root, textvariable=self.password_file_var, width=30)

        self.button= tk.Button(root,text="Enregistrer",command=self.get_fichier)
    
        self.label_titre.pack(pady=5)
    
        self.label_cle.pack(pady=5)
        self.entry_cle.pack(pady=5)

        self.label_mdp.pack(pady=5)
        self.entry_mdp.pack(pady=5)
        self.button.pack(pady=5)

    def get_fichier(self):
         key= self.entry_cle.cget("text")
         mdp= self.entry_mdp.cget("text")

         tab= [key,mdp]
         return tab







