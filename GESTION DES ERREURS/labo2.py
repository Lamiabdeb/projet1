
class AdresseIpInvalidError(Exception):
    def __init__(self, message):
        super().__init__(message)

def valider_ip (ip):
    ipliste=ip.split(".")

    if len(ipliste)!=4:
        raise AdresseIpInvalidError("l'adrees IP doit contenir exactement 4 partie")

    for partie in ipliste:
        if not partie.isdigit():
            raise AdresseIpInvalidError("l'adresse doit etre des digit")


    for partie in ipliste:
        if int(partie)<0 or int(partie)>255:
            raise AdresseIpInvalidError("l'adresse doit etre entre 0 et 255")


while True:
    try:
        valider_ip(input("Ecrire une adresse ip valide"))
        print("Adresse ip valide")
        break
    except AdresseIpInvalidError as e:
        print(f" {e}")

