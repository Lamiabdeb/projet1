"""import datetime

aujourdhui = datetime.datetime.now()

annee = aujourdhui.year
mois = aujourdhui.month
jour = aujourdhui.day

print(f"Aujourd'hui : {jour}/{mois}/{annee}")

try:
    annee = int(input("Taper la valeur de annee : "))
    while annee < 1900 or annee > 2026:
        print("❌ Erreur: vous devez entrer une annee entre 1900 et 2026.")
        annee = int(input("Taper la valeur de annee : "))

except ValueError:
    print("❌ Erreur: vous devez entrer un nombre entier")
    annee = int(input("Taper la valeur de annee : "))
else:

    print("annee de naissance", annee)

annee = int(input("Taper la valeur de annee : "))###
"""
import datetime

def demander_annee_naissance():
    annee_actuelle=datetime.datetime.now().year
    while True:
        try:
            annee=int(input("Veuillez entrer votre année de naissance :"))

            if 1900<=annee<=annee_actuelle:
                return annee
            else:
                print(f"⚠️ Année invalide. Veuillez entrer une année entre 1900 et {annee_actuelle}.\n")
        except ValueError:
            print("❌ Erreur : Vous devez entrer un nombre entier. Veuillez réessayer.")

annee_naissance=demander_annee_naissance()
print(f"✅ Merci ! Vous avez")