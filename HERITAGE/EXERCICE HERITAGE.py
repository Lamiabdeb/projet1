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
        print("Appareil connecte")
    def deconnecter(self):
        self._connecte=False
        print("Appareil deconnected")
    def afficher_info(self):
        return f"IP: {self._ip}\nNom: {self._nom}\nconnecte: {self._connecte}"


class serveur(AppareilReseau):
    __systeme_dexploitation:str
    __nb_services:int

    def __init__(self, ip:str, nom:str, systeme_exploitation:str,nbre_services:int):
        super().__init__ (ip, nom)
        self.__systeme_exploitation=systeme_exploitation
        self.__nb_services=nbre_services
    def demmarrer_service(self):
        print("Serveur demmarrer ")

    def afficher_info(self):
        return super().afficher_info() + f" | systeme_exploitation : {self.__systeme_exploitation} | nb_services : {self.__nb_services}"

class Routeur(AppareilReseau):
    __nb_interfaces:str
    __fireware_version:str

    def __init__(self,ip:str,nom:str, connecte:bool, nb_interfaces:int, fireware_version:str):
        super().__init__(ip, nom)
        self.__nb_interfaces=nb_interfaces
        self.__fireware_version=fireware_version

    def redemer_service(self):
        print("Routeur redemer ")
        
    def afficher_info(self):
        return super().afficher_info() + f" | nb_interfaces : {self.__nb_interfaces} | fireware_version : {self.__fireware_version}"


server1=serveur("192.168.1.1","A","A",1)
server1.afficher_info()

print(server1.afficher_info())
server1.deconnecter()










