class Alerte:
    _id:int
    _source:str
    _niveau:str
    _active:bool

    def __init__(self, id:int, source:str, niveau:str):
        self._id=id
        self._source=source
        self._niveau=niveau
        self._active=True

    def get_niveau(self):
        return self._niveau

    def desactiver(self):
        self._active=False
        print("Alerte désactivée")

    def afficher_info(self):
        return f"ID :{self._id} | Source: {self._source} | Niveau : {self._niveau} | Active : {self._active}"


class AlerteIntrusion(Alerte):
    __ip:str
    __nb_tentatives:int

    def __init__(self, id:int, source:str, niveau:str, ip:str, nb_tentatives:int):
        super().__init__(id,source,niveau)
        self.__ip=ip
        self.__nb_tentatives=nb_tentatives

    def analyser_risque(self):
        if self.__nb_tentatives>5:
            print("Risque élevé : attaque brute force")
        else:
            print("Tentatives faibles")

    def afficher_info(self):
        return  super().afficher_info()+f" | IP : {self.__ip} | Tentatives : {self.__nb_tentatives}"

class AlerteMalware(Alerte):
    __type_malware:str
    __fichier_infecte:str

    def __init__(self,id:int, source:str, niveau:str, type_malware:str, fichier_infecte:str):
        super().__init__(id,source,niveau)
        self.__type_malware=type_malware
        self.__fichier_infecte=fichier_infecte

    def isoler_machine(self):
        print("Machine isolée du réseau")

    def afficher_info(self):
        return  super().afficher_info()+f" | Malware : {self.__type_malware} | Fichier : {self.__fichier_infecte} "


a1=AlerteIntrusion(101,"Firewall","Élevé","192.168.1.10",8)
print(a1.afficher_info())
a2=AlerteMalware(202,"Antivirus","Critique","Ransomware","facture.pdf")
print(a2.afficher_info())

a1.analyser_risque()
a2.isoler_machine()

alertes = [a1, a2]
for alerte in alertes:
    print(alerte.afficher_info())









