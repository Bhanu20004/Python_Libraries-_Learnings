import numpy as np 

#create a view 

np1=np.array([1,2,3,4,5,6,7,8])

np2=np1.view()

print(f'Original NP1{np1}')
print(f'Original NP2{np2}')

np1[1]=56

print(f'Changed NP1{np1}')
print(f'Original NP2{np2}')



#create a copy
np2=np1.copy()

print(f'Original NP1{np1}')  
print(f'Original NP2{np2}')

np2[4]=69

print(f'Changed NP1{np1}')
print(f'Original NP2{np2}')

