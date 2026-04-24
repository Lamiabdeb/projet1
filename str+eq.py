# Définition de la classe Personne
class Personne:

    # Constructeur : exécuté lors de la création d'un objet Personne
    def __init__(self, nom:str,age:int):
        self.nom = nom
        self.age=age

    def __eq__(self, p2):
        return self.nom.lower()==p2.nom.lower()

    def __str__(self):
        return f"Personne nommée :{self.nom} age: {self.age}"

# ===============================
# Programme principal
# ===============================

# Création du premier objet Personne
p1 = Personne("jEaN MeuNier",45)

# Création du deuxième objet Personne
p2 = Personne("JeAn meunieR",20)

print(p1==p2)

print(p1)
print(p2)

