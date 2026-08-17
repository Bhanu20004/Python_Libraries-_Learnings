import numpy as np 

array=np.array([[['A','B','C'],['A','B','C'],['A','B','C']],
                [['A','B','C'],['A','B','C'],['A','B','C']],
                [['A','B','C'],['A','B','C'],['A','B','C']]])




print(array[1,1,2] ) # multidimensional indexing 


word=array[0,0,0] + array[1,1,1] + array[1,2,1]
print(word )
