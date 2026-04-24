import numpy as np
print("mediqne", np.median([1,3,9]))

print("ecart type", np.std([1,3,9]))

print("max=", np.max([4, 9, 2]))
print("min=", np.min([4, 9, 2]))


print("somme= " ,np.sum([1, 2, 3]))


print("la puissance=", np.sqrt([1, 4, 9]))

print("tri croissant", np.sort([3, 1, 2]))

print("table valeur unique", np.unique([1, 2, 2, 3, 1]))

print("Intersection =", np.intersect1d([1, 2, 3], [2, 3, 4]))

tab=np.array([1, 22, 3])
print(np.all(tab > 0))

tab=np.array([0, -22, 0])
print(np.any(tab > 0))

croissance = np.diff([100, 120, 150, 130])
print("croissance=", croissance)









