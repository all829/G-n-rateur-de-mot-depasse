from cryptography.fernet import Fernet
import base64

class Crypte:
    def __init__(self, root, fichier_cle: str):
        self.root = root

        self.fichier_cle = fichier_cle
        self.cle = self.charger_ou_generer_cle()
        self.fernet = Fernet(self.cle)

    def charger_ou_generer_cle(self):
        """Charge une clé existante ou en génère une nouvelle si le fichier n'existe pas."""
        try:
            with open(self.fichier_cle, "rb") as file:
                key = file.read()
                Fernet(key)

                return key
        except (ValueError, FileNotFoundError):

            try:
                key = Fernet.generate_key()

                with open(self.fichier_cle, "wb") as file:
                    file.write(key)

                return key
            except FileNotFoundError:
          

                key_brut = b"00000000000000000000000000000000" #cle par default
                key = base64.urlsafe_b64encode(key_brut)
               
                return key

    def crypte(self, mdp):
        """ Chiffre le mot de passe et l'enregistre dans le fichier. """
        return self.fernet.encrypt(mdp.encode()).decode()

    def decrypte(self, mdp_crypte):
        """ Déchiffre le mot de passe stocké. """
        try:
            return self.fernet.decrypt(mdp_crypte.encode()).decode()
        except Exception:
            return "NOT FOUND"