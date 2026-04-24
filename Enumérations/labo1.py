from enum import Enum,auto

class TypeAlert(Enum):
    INTRUSION=auto()
    MALWARE=auto()
    PHISHING=auto()
    DDOS=auto()
    ACCES_NON_AUTORISE=auto()

class Alerte:
    id_alerte:str
    date:str
    type_alerte:TypeAlert

    def __init__(self, id_alerte:str, date:str, type_alerte:TypeAlert):
        self.id_alerte=id_alerte
        self.date=date
        self.type_alerte=type_alerte

    def repondre(self):
        print("Alerte détectée : "+self.type_alerte.name)
        print("ID:"+self.id_alerte+" Date : "+self.date)
        if self.type_alerte==TypeAlert.INTRUSION:
            print("Action : Détecter et isoler l’intrusion immédiatement.")
        elif self.type_alerte==TypeAlert.MALWARE:
            print("Action : Lancer l’analyse antivirus et mettre en quarantaine.")
        elif self.type_alerte==TypeAlert.PHISHING:
            print("Action : Alerter les utilisateurs et bloquer les emails suspects.")
        elif self.type_alerte==TypeAlert.DDOS:
            print("Action : Activer la mitigation DDOS et contacter le fournisseur.")
        elif self.type_alerte==TypeAlert.ACCES_NON_AUTORISE:
            print("Action: Suspendre l’accès et lancer une enquête.")

def afficher_types_alerte():
    print("Liste des types d'alerte disponibles : ")
    for alerte in TypeAlert:
        print(f"- {alerte.name} (valeur interne: {alerte.value})")

def choisir_alerte_par_numero():
    numero=int(input("\nEntrez le numéro de l'alerte :"))
    for alerte in TypeAlert:
        if alerte.value==numero:
            return alerte

def sauvegarder_alerte(alerte):
    with open("alerte_sauvegardee.txt","a") as fichier:
        fichier.write(alerte.name+"\n")
    print("\nL'alerte "+alerte.name+" a été suvegarder")

afficher_types_alerte()
type_choisi=choisir_alerte_par_numero()
mon_alerte=Alerte("A001","2026-03-18",type_choisi)
mon_alerte.repondre()
sauvegarder_alerte(type_choisi)