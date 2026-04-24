####Écrire un programme qui demande les coordonnées de deux points
###(x1, y1) et (x2, y2), puis calcule la distance entre eux avec la formule :

###distance = √[(x2 - x1)² + (y2 - y1)²]

from math import sqrt
x1=float(input("enter x1 number = "))
y1=float(input("enter Y1 number = "))
x2=float(input("enter X2 number ="))
y2=float(input("enter Y2 number = "))

distance=sqrt(((x2-x1)**2)+((y2-y1)**2))
print("distance entre les deux points = ",round(distance,2))





