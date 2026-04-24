
import math



def factorielle(n):
    resultat = math.factorial(n)
while True:
    try:
        n = int(input(" ENTRERZ UN NOMBRE ENTIER POSITIF"))
        if n<0:
            print("❌ Erreur : Vous devez entrer un nombre entier.")
            n = int(input(" ENTRERZ UN NOMBRE ENTIER POSITIF"))

    except ValueError:
        print

import math

while True:
    try:
        n = int(input("Entrez un nombre entier pour calculer sa factorielle:"))
        if n < 0:
            print("❌ Erreur : La factorielle n’est définie que pour les entiers positifs ou nuls.")
        else:
            fact = 1
            for i in range(1, n + 1):
                fact = fact * i
            print(f"La factorielle de {n} est : {fact}")
            break
    except ValueError:
        print("❌ Erreur : Vous devez entrer un nombre entier. Veuillez réessayer.")
