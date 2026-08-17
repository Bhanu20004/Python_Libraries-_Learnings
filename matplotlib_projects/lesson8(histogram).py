import matplotlib.pyplot as plt
import numpy as np 

# Histogram = A  visual representation of the distribution of quantative
#             data. they group values into bins (intervals)and count how
#             many fall in the each range.

scores= np.random.normal(loc=80,scale=10, size=100)  
                         # loc = center number
                         # scale= distance from each number from the center
                         # size= max num  

scores=np.clip(scores,0,100)     # setting the min and max bounds                    

plt.hist(scores, bins=10,
                 color="darkgreen",
                 edgecolor="black")

plt.title("exam scores")
plt.xlabel("score")
plt.ylabel("student")
plt.show()