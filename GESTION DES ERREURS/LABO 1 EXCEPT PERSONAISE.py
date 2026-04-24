

class NomUtilisateurInvalideError(Exception):
    def __init__(self, message):
        super().__init__(message)

def verifier_user (username):
    for c in username:
        if c==" ":
            raise NomUtilisateurInvalideError("Nom utilisateur ne doit pas contenir d'espace veuillez réessayer")
        if len(username)<4:
            raise NomUtilisateurInvalideError(" LE nom d'utlisateur doit contenir au mois 4 caracteres")

while True:

    try:
        verifier_user(input("Entrez un nom d'utilisateur: ")
        print("Nom utilisateur accepté")
        break

    except NomUtilisateurInvalideError as e:
        print(f" {e}")