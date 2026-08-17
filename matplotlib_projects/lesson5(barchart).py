import matplotlib.pyplot as plt
import numpy as np

#Barcharts= comparision of categories of data by representing each category
# with a bar.

students=np.array([1,2,3,4,5])
marks=np.array([94,23,76,99,62])

plt.title('Marksheet', 
          family='Times new roman' , 
          size='20' , 
          fontweight='bold',
          color="darkgreen" )

plt.xlabel('students',fontsize='25',
                  family='times new roman',
                  fontweight='bold',
                  color='darkgreen')

plt.ylabel('marks',fontsize='25',
                  family='times new roman',
                  fontweight='bold',
                  color='darkgreen')

plt.bar(students,marks)
plt.show()

