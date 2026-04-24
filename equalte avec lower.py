class Personne:

    # Constructeur : exécuté lors de la création d'un objet Personne
    def __init__(self, nom):
        self.nom = nom

    def __equals1__(self, p2):
        return self.nom.lower()==p2.nom.lower()

# ===============================
# Programme principal
# ===============================

# Création du premier objet Personne
p1 = Personne("Jean meunier")

# Création du deuxième objet Personne
p2 = Personne("Jean meunier")

print(p1==p2)