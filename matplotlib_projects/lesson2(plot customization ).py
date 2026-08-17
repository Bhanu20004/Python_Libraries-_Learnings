import matplotlib.pyplot as plt
import numpy as np 

x=np.array([1,2,3,4,5])
y=np.array([12,54,6,65,34])
z=np.array([14,43,42,21,75])
a=np.array([24,53,22,11,45])

line_style=dict( marker='o',     # dictionary created 
               markersize='7',
               markerfacecolor='green',
               markeredgecolor='pink',
               linestyle='solid',
               linewidth='2',
                )

plt.plot(x,y,**line_style)
plt.plot(x,z,**line_style,color='red')
plt.plot(y,a,**line_style,color='black')
plt.show()