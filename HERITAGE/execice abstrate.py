
from abc import ABC,abstractmethod

class Employees(ABC):
    _matricule:str
    _nom:str
    _prénom:str
    _date_de_naissance:str


    def __init__(self, matricule:str, nom:str, prénom:str, date_de_naissance:str):
        self._matricule=matricule
        self._nom=nom
        self._prénom=prénom
        self._date_de_naissance=date_de_naissance

    def __str__(self):
        return f"matricule={self._matricule},nom={self._nom},prénom={self._prénom},date_de_naissance={self._date_de_naissance}"
    @abstractmethod
    def get_salaire(self):
        pass

class ouvrier(Employees):
    __ancienneté:int

    def __init__(self, matricule:str, nom:str, prénom:str, date_de_naissance:str,ancienneté):
        super().__init__( matricule, nom, prénom, date_de_naissance)
        self.__ancienneté=ancienneté

    def get_salaire(self):
        return (self.__ancienneté*100+1700)

    def __str__(self):
        return f"ouvrier : {super().__str__()}, ancienneté={self.__ancienneté}"

class cadre(Employees):
    __indice: int

    def __init__(self, matricule: str, nom: str, prénom: str, date_de_naissance:str, indice: int):
        super().__init__(matricule, nom, prénom, date_de_naissance)
        self.__indice = indice

    def get_salaire(self):
        if self.__indice ==1:
            return "3000"
        elif self.__indice ==2:
            return "4000"
        elif self.__indice ==3:
            return "5000"
        else:
            return "6000"

    def __str__(self):
        return f"cadre : {super().__str__()}, indice={self.__indice}"



ouvrier1=ouvrier("12345R","JOE","BEGERON","11/7/1987",5)
print(ouvrier1.get_salaire())
print(ouvrier1)








