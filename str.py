class Personne:

    # Constructeur : exécuté lors de la création d'un objet Personne
    def __init__(self, nom):
        self.nom = nom

    def __eq__(self, p2):
        return self.nom==p2.nom

    def __str__(self):
        return "Personne("+self.nom+")"

# ===============================
# Programme principal
# ===============================

# Création du premier objet Personne
p1 = Personne("Jean meunier")

# Création du deuxième objet Personne
p2 = Personne("Jean meunier")

print(p1==p2)
print(p1)