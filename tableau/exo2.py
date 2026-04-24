import numpy as np
import matplotlib.pyplot as plt
import numpy as np

connexions=np.random.randint(0,101,(5,24))

print("Tentatives de connexions (5 jours * 24 heures)")
print(connexions)

jours=["Lundi","Mardi","Mercredi","Jeudi","Vendredi"]

totaux_jour=np.sum(connexions, axis=1)

max_total=0
jour_max=""

for i in range(len(jours)):
    print(f"{jours[i]}: {totaux_jour[i]} tentatives")
    if totaux_jour[i]>max_total:
        max_total=totaux_jour[i]
        jour_max=jours[i]

print(f"Le jours le plus actif est {jour_max} avec {max_total} tentatives")