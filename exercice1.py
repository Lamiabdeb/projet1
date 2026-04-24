
class Tentativedeconnexion:
    utilisateur: str
    ip: str
    statut: str



    def __init__(self, utilisateur, ip, statut):
        self.utilisateur = utilisateur
        self.ip = ip
        self.statut = statut


    def __eq__(self, t2):
        return self.utilisateur==t2.utilisateur

    def __str__(self):

        return "Tentative de connexion","utilisateur=",self.utilisateur,"ip="+self.ip,"statut="+self.statut


t1=Tentativedeconnexion("admin","192.168.1.20","echec")
t2=Tentativedeconnexion("admin","192.168.1.20","succes")
t3=Tentativedeconnexion("user","192.168.1.30","echec")
print(t1)
print(t2)
print(t3)

print(t1.__eq__(t2))
print(t1.__eq__(t3))