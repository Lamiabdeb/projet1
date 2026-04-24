import numpy as np

connexions= np.array([20,18,25,30,22,19,17])
jours=np.array(["lundi","mardi","mercredi","jeudi","vendredi","samedi","dimanche"])

print("connexions détectés chaque jour:")
for i in range (0,7):
    print(jours[i],":",connexions[i], "connexions")

Total_connexions=np.sum(connexions)
print("Total de connexions de la semaine est: ", Total_connexions)
moyenne_connexions=Total_connexions/7
print(f"La moyenne de connexion par jour est : {moyenne_connexions:.2f}")

if moyenne_connexions > 20:
    print("⚠️ Alerte : activité anormale.")
else:
    print("✅ Semaine calme." )

print("jours avec plus de 20 connexions:")
for i in range (0,7):
    if connexions[i] > 20:
        print(jours[i],":",connexions[i])



