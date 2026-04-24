
from abc import ABC,abstractmethod
class Vehicule(ABC):
    _immatriculation:str
    _modele:str
    _tarif_journalier:float
    def __init__(self,immatriculation:str,modele:str,tarif_journalier:float):
        self._immatriculation=immatriculation
        self._modele=modele
        self._tarif_journalier=tarif_journalier

    @abstractmethod
    def calculer_tarif(nbre_jours_location):
        pass

    def __str__(self):
        return f"immatriculation={self._immatriculation},modele={self._modele},tarif_journalier={self._tarif_journalier}"

class Voiture(Vehicule):
    __nb_places:int

    def __init__(self,immatriculation:str,modele:str,tarif_journalier:float,nb_places:int):
        super().__init__(immatriculation,modele,tarif_journalier)
        self.__nb_places=nb_places
    def calculer_tarif(self,nbre_jours_location):
        if nbre_jours_location>7:
            return (self.__tarif_journalier * nbre_jours_location*(0.95))
        else:
            return  (self.__tarif_journalier * nbre_jours_location)

    def __str__(self):
        return f"vehicule : {super().__str__()}, nb_places={self.__nb_places}"

class Camion(Vehicule):
    __capacite_chargement:float

    def __init__(self,immatriculation:str,modele:str,tarif_journalier:float,capacite_chargement:float):
        super().__init__(immatriculation,modele,tarif_journalier)
        self.__capacite_chargement=capacite_chargement

    def calculer_tarif(self,nbre_jours_location):
        if self.__capacite_chargement>10:
            return (self.__tarif_journalier * nbre_jours_location*(1.2))
        else:
            return  (self.__tarif_journalier * nbre_jours_location)

    def __str__(self):
        return f"vehicule : {super().__str__()}, capacite_chqrgement={self.__capacite_chargement}"


class Moto(Vehicule):
    __cylindree:int

    def __init__(self, immatriculation: str, modele: str, tarif_journalier: float, cylindree: int):
        super().__init__(immatriculation, modele, tarif_journalier)
        self.__cylindree = cylindree

    def calculer_tarif(self,nbre_jours_location):
        if self.__cylindree > 500:
            return (self.__tarif_journalier * nbre_jours_location*(1.1))
        else:
            return (self.__tarif_journalier * nbre_jours_location)

    def __str__(self):
        return f"vehicule : {super().__str__()}, cylindree={self.__cylindree}"

class AgenceLocation:

    __adresse_agence:str
    __stock:list[Vehicule]
    def __init__(self,adresse_agence:str):
        self.__adresse_agence=adresse_agence
        self.__stock=[]

    def __ini__adresse_agence(self,adresse_agence:str):
        self.__adresse_agence=adresse_agence

    def ajouter_vehicule(self, V:Vehicule):
        self.__stock.append(V)

    def afficher_vehicule(self):
        return  (list)

    def rechercher_vehicule(immatriculation,nbre_jours_location):
        if self.__immatriculation==immatriculation:
            return (calculer_tarif(immatriculation,nbre_jours_location))

        else:
            return("il n'y a pas d'information")



montreal=AgenceLocation("montreal")

V1=Voiture("123456","toyota",50,4)
V2=Moto("12543","mazda",20,50)
V3=Camion("12543","honda",2,7)

montreal.ajouter_vehicule(V1)
montreal.ajouter_vehicule(V2)
montreal.ajouter_vehicule(V3)

rechercher_vehicule("123456")
