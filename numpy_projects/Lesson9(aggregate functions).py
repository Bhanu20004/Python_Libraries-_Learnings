import numpy as np 

#Aggregate functions = summarize data and typicallty return a single value 

array=np.array([[1,2,3,4,5],
                [6,7,8,9,0]])

# print(np.sum(array))
# print(np.mean(array))
# print(np.std(array))


print(np.sum(array,axis=0))# prints from all the columns 
print(np.sum(array,axis=1))# prints from all the rows 



