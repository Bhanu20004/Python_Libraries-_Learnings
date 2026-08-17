import numpy as np
 #slicing in numpy arrays 

np1= np.array([1,2,3,4,5,6,7])
print(np1[1:5])



#return from something to the end of the array ?
print(np1[3:])


#returm negative slices (whatr it does is it countrs from the bcak )
print(np1[-3:-1]) # prints 5 and 6  {uptill -1 but not -1}


#steps
print(np1[1:5])# prints from order 1 to 5 
print(np1[1:5:2]) # the  2 means it prints from 1 to 5 in the steps of 2 


#steps on the entire array
print(np1[::2]) # prints from start to bottom in the steps of 2 
print(np1[::3]) # prints from start to bottom in the steps of 3 

#2- d array slicing 
# pull out a single item from the 2-d array
np2=np.array([[1,2,3,4,5],
              [6,7,8,9,0]])
print(np2[1,3])

#slicing a 2-d array
print(np2[0:1,1:4]) # the  first 0: 1 denotes row from 0 to 1 but not 1 , the second one denotes the number w e wanna slice

#slice from both rows 
print(np2 [0:2, 1:3])