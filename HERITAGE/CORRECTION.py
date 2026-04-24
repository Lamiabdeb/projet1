class AppareilReseau:
    _ip:str
    _nom:str
    _connecte:bool

    def __init__(self, ip:str, nom:str):
        self._ip=ip
        self._nom=nom
        self._connecte=False

    def connecter(self):
        self._connecte=True
        print(self._nom," maintenatnt connecté.")

    def deconnecter(self):
        self._connecte=False
        print(self._nom," maintenatnt déconnecté.")

    def afficher_info(self):
        return f"Nom: {self._nom} | IP: {self._ip} | Connecté : {self._connecte}"


class Serveur(AppareilReseau):
    __systeme_exploitation:str
    __nb_services:str

    def __init__(self,ip:str, nom:str,systeme_exploitation:str, nb_services:str):
        super().__init__(ip, nom)
        self.__systeme_exploitation=systeme_exploitation
        self.__nb_services=nb_services

    def demarrer_services(self):
        print("Démarrage de ",self.__nb_services)

    def afficher_info(self):
        return  super().afficher_info()+f" | OS: {self.__systeme_exploitation} | Services: {self.__nb_services}"

class Routeur(AppareilReseau):
    __nb_interfaces:int
    __firmware_version:str

    def __init__(self,ip:str, nom:str,nb_interfaces:int,firmware_version:str):
        super().__init__(ip, nom)
        self.__nb_interfaces=nb_interfaces
        self.__firmware_version=firmware_version


    def redemarrer(self):
        print("Redémarrage du routeur ",self._nom)

    def afficher_info(self):
        return  super().afficher_info()+f" | nb interfaces: {self.__nb_interfaces} | Version: {self.__firmware_version}"

serveur1=Serveur("192.168.1.10","Serveur principal","Linux",12)
serveur1.connecter()


routeur1=Routeur("192.168.1.1","Routeur central",4,"v2.3.1")
routeur1.connecter()
routeur1.redemarrer()
print(serveur1.afficher_info())
print(routeur1.afficher_info())
appareils=[serveur1,routeur1]

for a in appareils:
    print(a.afficher_info())