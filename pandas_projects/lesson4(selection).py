import pandas as pd 

df=pd.read_csv("data.csv",index_col="Name")

# selection by column

# print(df["Height"].to_string())  # prints the column

# print(df["Weight"].to_string())  # prints weight

# print(df[["Name","Height","Weight"]].to_string()) # prints 3 columns

# print(df.loc["Charizard":"Blastoise", ["Height","Weight"]])

# print(df.iloc[0:11:2,0:3])


pokemon= input("Enter a name of a pokemon:")

try:
    print(df.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")    