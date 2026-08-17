import pandas as pd 
# csv = comma seperated value

df= pd.read_csv("data.csv")
# print(df.to_string())  #to_string() - prints the entire data instead of truncated version

print(df)