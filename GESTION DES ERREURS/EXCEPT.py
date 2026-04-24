i= 8
try:
    j = int(input("Taper la valeur de j : "))
except ZeroDivisionError:
    print("❌ Erreur : division par zéro interdite.")
except ValueError:
    print("❌ Erreur: vous devez entrer un entier valide.")
else:
    resultat = i / j
    print(resultat)
print("Apres probleme")

