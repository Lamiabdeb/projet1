from abc import ABC, abstractmethod

class Equipement(ABC):
    _nom:str
    _numero:int
    _marque:str
    _est_allume: bool

    def __init__(self, nom:str, numero:int, marque:str, est_allume: bool):
        self._nom=nom
        self._marque=marque
        self._numero=numero
        self._est_allume=est_allume

    @abstractmethod
    def executer_tache(self):
        pass

    @abstractmethod
    def effectuer_maintenance(self):
        pass

    def __str__(self):
        if self._est_allume:
            etat="Allumé"
        else:
            etat="Éteint"
        return f"{self.__class__.__name__} | Num: {self._numero} | Nom: {self._nom} | Marque: {self._marque} | État: {etat}"

class Ordinateur(Equipement):
    __capacite_ram:int

    def __init__(self,nom:str, numero:int, marque:str, est_allume: bool, capacite_ram:int):
        super().__init__(nom, numero,marque,est_allume)
        self.__capacite_ram=capacite_ram

    def executer_tache(self):
        print(f"[Ordinateur {self._nom}] Exécution d’un programme avec {self.__capacite_ram} Go de RAM.")


    def effectuer_maintenance(self):
        print(f"[Ordinateur {self._nom}] Nettoyage du disque et mise à jour de l’antivirus.")

    def __str__(self):
        return super().__str__()+f", RAM: {self.__capacite_ram} GO"


class Imprimante(Equipement):
    __vitesse_impression:int

    def __init__(self, nom: str, numero: int, marque: str, est_allume: bool, vitesse_impression: int):
        super().__init__(nom, numero, marque, est_allume)
        self.__vitesse_impression=vitesse_impression

    def executer_tache(self):
        print(f"[Imprimante {self._nom}] Impression à {self.__vitesse_impression} pages/minute.")


    def effectuer_maintenance(self):
        print(f"[Imprimante {self._nom}] Vérification des cartouches et calibrage des têtes.")

    def __str__(self):
        return super().__str__()+f", Vitesse: {self.__vitesse_impression} ppm"

class Serveur(Equipement):
    __nombre_utilisateur:int

    def __init__(self,nom:str, numero:int, marque:str, est_allume: bool, nombre_utilisateur:int):
        super().__init__(nom, numero,marque,est_allume)
        self.__nombre_utilisateur=nombre_utilisateur

    def executer_tache(self):
        print(f"[Serveur {self._nom}] Traitement de requêtes pour {self.__nombre_utilisateur} utilisateurs.")

    def effectuer_maintenance(self):
        print(f"[Serveur {self._nom}] Sauvegarde des données et redémarrage sécurisé.")

    def __str__(self):
        return super().__str__() + f", Utilisateurs: {self.__nombre_utilisateur}."

class ParcInformatique:
    __equipements:list

    def __init__(self):
        self.__equipements=[]

    def ajouter_equipement(self,equipement):
        self.__equipements.append(equipement)

    def executer_toutes_taches(self):
        print("\nExécution de toutes les taches : ")
        for e in self.__equipements:
            e.executer_tache()

    def maintenir_le_parc(self):
        print("\nMaintenance du parc : ")
        for e in self.__equipements:
            e.effectuer_maintenance()

    def afficherEquipements(self):
        print("\nÉquipements du parc informatique : ")

        print("\nOrdinateurs : ")
        for e in self.__equipements:
            if isinstance(e, Ordinateur):
                print(e)

        print("\nImprimantes : ")
        for e in self.__equipements:
            if isinstance(e, Imprimante):
                print(e)

        print("\nServeurs : ")
        for e in self.__equipements:
            if isinstance(e, Serveur):
                print(e)

parc=ParcInformatique()

parc.ajouter_equipement(Ordinateur("dell xps",101,"dell",True,16))
parc.ajouter_equipement(Ordinateur("MacBook Pro",102,"Apple",False,32))

parc.ajouter_equipement(Serveur("serveur1",103,"IBM",True,150))
parc.ajouter_equipement(Serveur("serveur2",104,"DELL",False,250))

parc.ajouter_equipement(Imprimante("hp laserJet",105,"HP",True,25))
parc.ajouter_equipement(Imprimante("Canon pixma",106,"CANON",False,36))


parc.afficherEquipements()
parc.executer_toutes_taches()
parc.maintenir_le_parc()



