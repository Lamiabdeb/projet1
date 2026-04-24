import numpy as np

listeincident=[12, 9, 14, 7, 8, 11, 13, 6, 15, 10, 9, 12]

incidents=np.array(listeincident)

print(incidents)
for i in range (0,12):
    print("le nombre d'incidents dans le mois",i+1,"est:",incidents[i])

print("moyenne des incidents est ",np.mean(incidents))

print("le maximum d'incidents est", np.max(incidents))

print("le minimum d'incidents est", np.min(incidents))

if np.max(incidents)>10:
    print("⚠️ Attention : Tendance élevée d’incidents.")
else:
    print("✅ Niveau d’incidents sous contrôle.")


for nbre in incidents:
    if nbre>12:
        print(nbre, end=" ")
print()

incidentsreduit=incidents*0.8
print(incidentsreduit)

print(np.sort(incidentsreduit))