import pandas as pd

# Data cleaning = The process of Fixing/Removing :
#                 incomplete, incorrect, or irrelevent data.
#                 ~75% of work dont with pandas is data cleaning.


df=pd.read_csv("data.csv")

#1   drop irrelevent columns.

# df=df.drop(columns=["Legendary","No"])

#2   Handle missing columns 


#3  df=df.dropna(subset=["Type2"])

# df=df.fillna({"Type2" : "Xaina" })  #4 fill non available values 

#5 Fix inconsistent values / Replace Names
#  df["Type1"]=df["Type1"].replace({"Grass":"Ghasphus",
#                                  "Fire" :"Aagoo",
#                                  "Water":"Pani" })

#6 Standardize Text

# df["Name"]=df["Name"].str.lower()


#7 Fix Data Types.

# df["Legendary"] = df["Legendary"].astype(bool)


#8 Remove Duplicates.

df= df.drop_duplicates()


print(df.to_string())