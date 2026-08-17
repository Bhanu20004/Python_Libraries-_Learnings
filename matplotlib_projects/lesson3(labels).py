import matplotlib.pyplot as plt
import numpy as np

x=np.array([2020,2021,2022,2023])
y1=np.array([15,24,34,45])
y2=np.array([17,25,39,5])
y3=np.array([11,14,24,35])

style=dict(marker='o',
           markersize='5',
           markerfacecolor='green',
           linestyle='solid')

plt.title('learning',fontsize='20',
                     color='darkgreen',
                     family='times new roman',
                     fontweight='bold')


plt.xlabel('Year',fontsize='25',
                  family='times new roman',
                  fontweight='bold',
                  color='darkgreen')

plt.ylabel('Students',fontsize='25',
                  family='times new roman',
                  fontweight='bold',
                  color='darkgreen')

plt.xticks(x)
plt.ticks_params(axis='both',
                 color='darkgreen')

plt.plot(x,y1,**style,color='red')
plt.plot(x,y2,**style,color='blue')
plt.plot(x,y3,**style,color='pink')

plt.show()
