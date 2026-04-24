class Compte:
    numero_compte:int
    nom_titulaire:str
    solde:float
    def __init__(self, numero_compte:int, nom_titulaire:str,  solde:float):
        self.numero_compte=numero_compte
        self.nom_titulaire=nom_titulaire
        self.solde=solde
    def crediter(self,montant:float):
        self.solde+=montant
    def debiter(self,montant:float):
        if montant <= self.solde:
            self.solde -= montant
        else:
            print("⚠️Erreur: Solde insuffisant")
    def afficher_compte(self):
        print(f"Numéro de compte : {self.numero_compte}\nTitulaire:{self.nom_titulaire}\nSolde actuel:{self.solde:.3f} $")
        print("Numéro de compte : ",self.numero_compte,"\nTitulaire:",self.nom_titulaire,"\nSolde actuel:",self.solde," $")

compte1=Compte(101,"Alice dupont",500.2365)
compte2=Compte(102,"Bob Martin",1200)
compte1.crediter(200)
compte1.debiter(100)
compte1.crediter(300)
compte1.debiter(100)
compte1.afficher_compte()
