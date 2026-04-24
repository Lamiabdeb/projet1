from idlelib.rpc import response_queue

import numpy as np

connexions=np.array([5, 4, 3, 2, 1, 1, 2, 3, 8, 12, 20, 30, 25, 28, 27, 24, 22, 20, 18, 15, 10, 8, 6, 32])
print("connexions=", connexions)

somconnexion=np.sum(connexions)
print("somconnexion=", somconnexion)

moyehoraire=np.mean(connexions)
print("moyenne horaire=", moyehoraire)

ecart_type=np.std(connexions)
print("ecart-type=", ecart_type)
h=0
for x in connexions:

    if x>=(ecart_type+moyehoraire):
        print("heure:",h,":",x,"connexion suspect")
        h=h+1
    else:
        h=h+1

for i in range(len(connexions)):
    c=connexions[i]
    if c>=(ecart_type+moyehoraire):
        print("heure:",h,":",x,"connexion suspect")

print()
for i in range (len(connexions)):
    c=connexions[i]
    if c>=30:
        print("heure:",i,":",x,"connex suspect")
