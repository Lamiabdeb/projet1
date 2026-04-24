from enum import Enum, auto

class NiveauSecurite(Enum):
    PUBLIC=auto()
    INTERNE=auto()
    CONFIDENTIEL=auto()
    SECRET=auto()
    TOP_SECRET=auto()

class Acces:
    niveau:NiveauSecurite

    def __init__(self,niveau):
        self.niveau=niveau

    def afficher_droits(self):
        print(f"Niveau choisi :{self.niveau.name}")
        if self.niveau==NiveauSecurite.PUBLIC:
            print("Consultation du site Internet public.")
        elif self.niveau==NiveauSecurite.INTERNE:
            print("Accès aux documents internes de l'entreprise.")
        elif self.niveau==NiveauSecurite.CONFIDENTIEL:
            print("Consultation de documents sensibles réservés aux employés autorisés.")
        elif self.niveau==NiveauSecurite.SECRET:
            print("Accès aux plans stratégiques et aux dossiers confidentiels.")
        elif self.niveau==NiveauSecurite.TOP_SECRET:
            print("Accès aux informations classifiées et hautement sensibles.")

    def verifier_autorisation(self, niveau_requis):
        if self.niveau.value>=niveau_requis.value:
            print("Acces autorise a cette ressource.")
        else:
            print("Acces refusé.")

def afficher_niveaux():
    print("Liste des niveaux de sécurité : ")
    for niveau in NiveauSecurite:
        print(f"{niveau.value}.{niveau.name}")

def choisir_niveau():
    numero=int(input("\nEntrez le numéro du niveau de sécurité : "))
    for niveau in NiveauSecurite:
        if niveau.value==numero:
            return niveau

def sauvegarder_acces(niveau):
    with open("niveau_acces.txt","a") as fichier:
        fichier.write(niveau.name+"\n")
    print(f"\n Niveau {niveau.name} sauvegardé aves succes")


afficher_niveaux()

niveau_choisi=choisir_niveau()

acces=Acces(niveau_choisi)

acces.afficher_droits()

sauvegarder_acces(niveau_choisi)

print("\n Vérification d'acces a un autre niveau ")
niveau_requis=choisir_niveau()
acces.verifier_autorisation(niveau_requis)