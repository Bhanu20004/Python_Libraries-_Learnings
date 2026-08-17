import pandas as pd 

# aggregate functions = Reduses a set of values into single summery value 
#                       used to summerize and analyze data often used with
#                       the groupby() function.
df=pd.read_csv("data.csv")

#   Applies to  Whole dataframe 

# print(df.mean(numeric_only=True))

# print(df.sum(numeric_only=True))

# print(df.min(numeric_only=True))

# print(df.max(numeric_only=True))

# print(df.count())



# For single column


# print(df["Height"].mean(numeric_only=True))

# print(df["Height"].sum(numeric_only=True))

# print(df["Weight"].min(numeric_only=True))

# print(df["Weight"].max(numeric_only=True))

# print(df["Type2"].count())




group = df.groupby("Type1")
# print(group["Height"].mean())

# print(group["Weight"].sum())
print(group["Height"].max())