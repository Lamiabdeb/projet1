import numpy as np


vente=np.random.randint(200,1001,6)
print(vente)

moy=np.mean(vente)
print("moyenne=", moy)

moy1=np.mean(np.random.randint(200,1001,6))
print("moyenne1=", moy1)