import numpy as np 

# rng=np.random.default_rng() # use seed to reproduce same numbers


# print(rng.integers(low=1,high=50,size=(2,3)))



# for floating point numbers
# np.random.seed(seed=1)

# print(np.random.uniform (low=1, high=4, size=(3,2)))


#To shuffle array
rng=np.random.default_rng()
array=np.array([1,2,3,4,5])
rng.shuffle(array)
print(array)






