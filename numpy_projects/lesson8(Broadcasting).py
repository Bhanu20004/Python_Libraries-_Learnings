import numpy as np 

# array1= np.array([[1,2,3,4]])
# array2= np.array([[2],[3],[4],[5]])

# print(array1.shape)
# print(array2.shape)

# print(array1*array2)


#broadcasting can only be done when they have equal number of rows and columns or either one
# of them has to be 1 



# multiplication via broadcasting 

array1=np.array([[1,2,3,4,5,6,7,8,9,10]])
array2=np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])


# print(array1.shape)
# print(array2.shape)

print(array1*array2)

