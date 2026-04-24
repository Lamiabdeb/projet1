from abc import ABC, abstractmethod
class Utilisateur(ABC):
    _nom:str
    def __init__(self,nom):
        self.nom=nom

    @abstractmethod
    def envoyer_message(self,destinataire,contenu):
        pass

class UtilisateursBasique(Utilisateur):
    def envoyer_message(self,destinataire,contenu):
        return(contenu)
class UtilisateursConfidentiel(Utilisateur):
    def envoyer_message(self,destinataire,contenu):
        return(contenu[::-1])

class UtilisateursUltraSecurise(Utilisateur):

    def envoyer_message(self,destinataire,contenu):

        alpha = "abcdefghijklmnopqrstuvwxyz"
        ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        message_crypté = ""
        for i in range(0, len(contenu)):
            lettre = contenu[i]

            if lettre in ALPHA:
                index = ALPHA.find(lettre)
                nouvel_index = (index + 3) % len(ALPHA)

                lettre = ALPHA[nouvel_index]
                message_crypté += lettre
            elif lettre in alpha:
                index = alpha.find(lettre)
                nouvel_index = (index + 3) % len(alpha)
                lettre = alpha[nouvel_index]
                message_crypté += lettre
            else:
                lettre = contenu[i]
                message_crypté += lettre

        return(message_crypté)

alice=UtilisateursBasique("Alice")
bob=UtilisateursConfidentiel("Bob")
charly=UtilisateursUltraSecurise("Charly")



print(f"Alice (UtilisateurBasique) -> Bob : {alice.envoyer_message(bob,'Bonjour')}")
print(f"Bob (UtilisateursConfidentiel) -> Charly : {bob.envoyer_message(alice,'Salut')}")
print(f"Charly (UtilisateursUltraSecurise) -> Alice : {charly.envoyer_message(bob,'Message Secret')}")