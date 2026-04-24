import math
from abc import ABC,abstractmethod

class FormeGeometrique(ABC):
    _posX:float
    _posY:float

    def __init__(self, posX:float, posY:float):
        self._posX=posX
        self._posY=posY

    def deplacer(self,nouv_posX:float,nouv_posY:float):
        self._posX=nouv_posX
        self._posY=nouv_posY

    def __str__(self):
        return f"PosX={self._posX},posY={self._posY}"

    @abstractmethod
    def surface(self):
        pass

    @abstractmethod
    def perimetre(self):
        pass

class Rectangle(FormeGeometrique):
    __longueur:float
    __largeur:float

    def __init__(self,posX:float, posY:float,longueur:float, largeur:float):
        super().__init__(posX,posY)
        self.__longueur=longueur
        self.__largeur=largeur

    def surface(self):
        return self.__largeur*self.__longueur

    def perimetre(self):
        return 2*(self.__longueur+self.__largeur)

    def __str__(self):
        return f"Rectangle : {super().__str__()}, longueur={self.__longueur},largeur={self.__largeur}"


class Cercle(FormeGeometrique):
    __rayon:float

    def __init__(self,posX:float, posY:float, rayon:float):
        super().__init__(posX, posY)
        self.__rayon=rayon

    def surface(self):
        return math.pi *self.__rayon**2

    def perimetre(self):
        return 2*math.pi*self.__rayon

    def __str__(self):
        return f"Cercle : {super().__str__()}, rayon={self.__rayon}"


r1=Rectangle(4,5,6,5)
print(r1)
print("Surface = ",r1.surface())

c1=Cercle(10,15,7)
c1.deplacer(20,30)
print(c1)












