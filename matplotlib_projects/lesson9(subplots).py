import matplotlib.pyplot as plt 
import numpy as np 

#Figure = the entire canvas 
# ax = a single plot(subplot)
x=np.array([1,2,3,4,5])
y=np.array([6,7,8,9,3])

figure,axes= plt.subplots(2,2)

axes[0,0].plot(x,y,color="darkgreen")
axes[0,0].set_title("x*2")

axes[0,1].bar(x,y,color="red")
axes[0,1].set_title("x*3")

axes[1,0].plot(x,y,color="blue")
axes[1,0].set_title("x*4")

axes[1,1].plot(x,y,color="red")
axes[1,1].set_title("x*5")

plt.tight_layout()
plt.show()