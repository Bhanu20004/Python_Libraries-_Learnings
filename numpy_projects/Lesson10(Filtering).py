import numpy as np

# Filtering = Process of selecting a few arrays  that satisfy the condition.

ages = np.array([[15,34,12,64,99,18,43],
                 [48,32,19,71,31,31,22]])

# teenagers= ages[ages<18]
# adults= ages[(ages>=18) & (ages<65)]
# seniors=ages[(ages>=70)]
# evens=ages[(ages%2==0)]


# print(evens)


# To preserve the shape of the array 

adults = np.where (ages >= 18 , ages , 0)  # 0 - is used to fill the missing number

print(adults)

print(adults.shape)