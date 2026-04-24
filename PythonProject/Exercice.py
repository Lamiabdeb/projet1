import numpy as np
tab=np.array ([1,2,3])
print(tab)

for x in tab:
    print(x,end=" ")
print()

tab1=np.zeros(4)
print(tab1)

tab2=np.ones(4)
print(tab2)
print()
tab3=np.arange(1,6)
print(tab3)

tab4=np.linspace(0,10,5)
print(tab4)

tab5=np.random.randint(0,15,6)
print(tab5)

tab5=np.random.rand(0,15,6)

moy=np.mean([4,5,6])
print(moy)



