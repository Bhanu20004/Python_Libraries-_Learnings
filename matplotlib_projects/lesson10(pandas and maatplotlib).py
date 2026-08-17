import pandas as pd
import matplotlib.pyplot as plt

type_count = df["Type"].value_counts()

plt.figure(figsize=(8, 5))
plt.barh(
    type_count.index,
    type_count.values,
    color="darkgreen",
    edgecolor="black"
)

plt.xlabel("Count")
plt.ylabel("Type")
plt.title("Type Distribution")
plt.show()