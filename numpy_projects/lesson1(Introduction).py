import numpy as np

# numpy - Numeric numpy    -- just prints out like a python list but numpy
np1= np.array([1,2,3,4,5,6,7])
print(np1)
print(np1.shape)

#range  -- prints the range in the numpy like range 1-4 etc.
np2=np.arange(7)
print(np2)


#step -- steps or skips the items told like given below from range 0-8 skip[ 2 ] items.
np3=np.arange(0,8,2)
print(np3)

#zeros -- prints everythings in just zeros
np4=np.zeros(15)
print(np4)

#multidimensional zeros  --- prints multidimensional zeros.
np5=np.zeros((3,6))
print(np5)

#full -- prints everynumber not just zeros.
np6=np.full((12), 5)
print(np6)

#multidimensional full -- prints multidimensional full 
np7=np.full((10,2),7)
print(np7)

#convert list into python numpy. -- converts py lists into numpy pretty much same.
bhanu_list=[1,2,3,4,5,6,7]
np8=np.array(bhanu_list)
print(np8)


# Day 1 ends here with basic learning.

