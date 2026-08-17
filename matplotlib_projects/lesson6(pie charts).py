import matplotlib.pyplot as plt
import numpy as np 

#Bar chart = Circular chart divided into slices to show percentages of the total
# , good for visualization among categories.


categories= ["firstyear","secondyear","thirdyear","fourthyear"]
values=np.array([43,77,97,34])
colors=["red","pink","yellow","purple"]

plt.pie(values,labels=categories,
               autopct="%1.1f%%",
               colors=colors,
               explode=[0,0,0,0.2],
               shadow="true",
               startangle=90)

plt.title("Bhanu college")


plt.show()