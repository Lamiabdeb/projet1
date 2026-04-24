import hashlib
from sys import excepthook

def calculer_hachage(fichier, algorithme="sha256"):

    try:
        h=hashlib.new(algorithme)

        with open(fichier, "rb") as f:

            while bolc := f.read(8192):
                h.update(bolc)
        return h.hexdigest()
    except FileNotFoundError:
        print("Fichier n'existe pas")
        return None
    except Exception as e:
        print("Erreur : ", e)
        return None

def calculer_hachage2(fichier, algorithme="md5"):
    try:
        h=hashlib.new(algorithme)
        with open(fichier, "rb") as f:
            while bolc := f.read(8192):
                h.update(bolc)
        return h.hexdigest()
    except FileNotFoundError:
        print("Fichier n'existe pas")
        return None
    except Exception as e:
        print("Erreur : ", e)
        return None
#######VERIFICATION L'INTEGRITE D'UN FICHIER
def verifier_integrite(fichier, algorithme="sha256"):
    hachage_calcule=calculer_hachage(fichier, algorithme)
    if hachage_calcule == hash_attendu:
        print("l'integrite du fichier est intacte")
    else:
        print("le fichier a ete modifie")

with open("mon_fichier.txt","w") as f:
    f.write("ceci est un test pour le calcul de l'empreinte du fichier.\n ")
    fichier="mon_fichier.txt"
hash_attendu=calculer_hachage(fichier)
if hash_attendu:
    print("empreinte fichier attendu avec sha256", hash_attendu)
else:
    print("calcul de l'empreinte a echoue")

md5_hash=calculer_hachage2(fichier,'md5')
sha256_hash=calculer_hachage(fichier,'sha256')
print (f"MD5 HASH: {md5_hash}")
print(f"SHA256 HASH: {sha256_hash}")

##########creation d'un fichier texte


print()

hachage_calcule=calculer_hachage(fichier)
if hachage_calcule==hash_attendu:
    print("empreinte fichier calculé avec sha256:", hachage_calcule)
else:
    print("calcul de l'empreinte a echoue:")


verifier_integrite(fichier)