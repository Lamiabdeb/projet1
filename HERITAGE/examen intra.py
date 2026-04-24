from abc import ABC, abstractmethod
import random
#######classe Abstraite Alerte
class Alerte(ABC):
    _id:str
    _date:str
    _gravite:str

    def __init__(self, id:str, date:str, gravite:str):
        self._id=id
        self._date=date
        self._gravite=gravite

    def __str__(self):
        return f"id : {self._id}, date : {self._date}, gravite : {self._gravite}"
    @abstractmethod
    def afficher_details(self):
        pass
#########classe intrusion
class Intrusion(Alerte):
    __source_ip:str

    def __init__(self, id:str, date:str, gravite:str, source_ip:str):
        super().__init__(id,date,gravite)
        self.__source_ip=source_ip
    def __str__(self):
        return super().__str__() + f", source_ip : {self.__source_ip}"

    def afficher_details(self):
        print("Intrusion detecte depuis l'IP ", self.__source_ip)

class LogicielMalveillant(Alerte):
    __nom_malware:str
    def __init__(self, id:str, date:str, gravite:str, nom_malware:str):
        super().__init__(id,date,gravite)
        self.__nom_malware=nom_malware
    def afficher_details(self):
        print("Malwere detecte: ", self.__nom_malware)

########classe Connexion suspecte

class ConnexionSuspecte(Alerte):
    __utilisateur:str
    def __init__(self, id:str, date:str, gravite:str, utilisateur:str):
        super().__init__(id,date,gravite)
        self.__utilisateur=utilisateur
        __utilisateur=utilisateur
    def __str__(self):
        return super().__str__() + f", utilisateur : {self.__utilisateur}"

    def afficher_details(self):
        print("Connexion suspecte detecte : ", self.__utilisateur)

#######Classe Systeme de surveillance
class SystemeSurveillance:
    __nom:str
    __alertes:list

    def __init__(self, nom:str):
        self.__nom=nom
        self.__alertes=[]

    def ajouter_alerte(self, alerte:Alerte):
        self.__alertes.append(alerte)

    def suprimer_alerte(self,id_recherche):
        for a in self.__alertes:
            if a._id == id_recherche:
                self.__alertes.remove(a)
                print ("Alerte",id_recherche, "suprime")
                return
        print("Alerte",id_recherche, "introuvable")


    def afficher_toutes_les_alerte(self):
        print("la liste de toutes les alarmes 'CyberWatch 360':")
        for a in self.__alertes:
            print("Alerte",a)

    def afficher_info_alerte(self,id_recherche):
        print ("info alerte",id_recherche)
        for a in self.__alertes:
            if a._id == id_recherche:
                print("Alerte", a)
                return

        print("alerte introuvable")



systeme=SystemeSurveillance("CyberWatch360")
Intrusion1=Intrusion("A001","2025-04-09","eleve","192.168.1.100")
logciel1=LogicielMalveillant("A002","2025-04-08","moyenne","spybot")
connexion1=ConnexionSuspecte("A003","2025-04-07","faible","admin_root")

systeme.ajouter_alerte(Intrusion1)
systeme.ajouter_alerte(logciel1)
systeme.ajouter_alerte(connexion1)

print("Alertes avant supressiom de A002")
systeme.afficher_toutes_les_alerte()
systeme.suprimer_alerte("A002")
print("alertes apres supresseion de A002")
systeme.afficher_toutes_les_alerte()
systeme.afficher_info_alerte("A003")



