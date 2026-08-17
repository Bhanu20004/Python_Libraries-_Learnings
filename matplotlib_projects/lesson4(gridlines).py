import matplotlib.pyplot as plt
import numpy as np

#grid()=Helps make plots easier to read by adding reference lines.

x=np.array([1,2,3,4,5])
y=np.array([12,34,53,64,12])

plt.grid(axis='x',
         linewidth='2',
         color='darkgreen',
         linestyle='dashed')

plt.plot(x,y, marker='o')
plt.show()