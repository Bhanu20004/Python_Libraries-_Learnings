import matplotlib.pyplot as plt
import numpy as np

# scatter graph = shows the relationship between two variables helps
                  # to identify a correlatiob (+,-,None)
                  # Example : study hours vs test scores.

x1=np.array([0,1,2,3,4,5,6,7,8,9]) # hours studied
y1=np.array([65,77,72,73,76,79,85,92,99,100])# marks obtained


x2=np.array([0,3,2,7,3,0,6,2,9]) 
y2=np.array([67,27,82,87,26,99,65,92,59])

plt.scatter(x1,y1 , color="darkgreen"  ,
             alpha=0.5, # transparency
             s=200,
             label="class a ")     # size


plt.scatter(x2,y2 , color="red"  ,
             alpha=0.5, # transparency
             s=200,
             label="class b")     # size



plt.title("students")
plt.legend()
plt.xlabel("hours studied")
plt.ylabel("marks obtained")

plt.show()