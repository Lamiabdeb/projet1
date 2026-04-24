import numpy as np

listeconnexion=[102,98,115,120,90,87,130,125,95,100,105,110]

connexions=np.array(listeconnexion)
print(connexions)
mois=["janvier","fevrier","mars","Avril","mai","juin","juillet","aout","septembre","octobre","novembre","decembre"]

print(mois)

for i in range(len(listeconnexion)):

    print("le nombre de connexions du mois",mois[i], ":", listeconnexion[i])

print("la somme de connxions est:",np.sum(connexions))

print("la moyenne des connexions est:",np.mean(connexions))

print("le maximum de connexions est:",np.max(connexions))

print("le minimum de connexions est:",np.min(connexions))

if np.mean(connexions)>110:
    print("⚠️ Risque de surcharge : Trop de connexions détectées")
else:
    print("✅ Activité normale.")

for i in range (len(connexions)):
    if connexions[i]>120:
        print("le mois ou le nombre de connexion depasse 120 est",mois[i],":",connexions[i])


connexionsreduit=connexions*0.9
print("connexionsreduit=",connexionsreduit)

print("connexions reduites en ordre croissant",np.sort(connexionsreduit))



