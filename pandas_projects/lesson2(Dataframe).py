import pandas as pd 

# Dataframes = In paandas dataframes are the tabular data structure with rows and 
#              columns . (2 Dimensional ) , similar to excel spreadsheet. 

data={"name":["spongebob","patrick","squidward"],
      "age":["21","22","23"]}

df=pd.DataFrame(data,index=["employee1","employee2","employee3"])

#print(df.iloc[2])

# to add a new column 
df["job"]=["cook","waiter","cashier"]

# to add a new row 
new_rows = pd.DataFrame([{
    "name": "sandy",
    "age": "28",
    "job": "scientist"
},{
    "name": "Mr crab",
    "age": "69",
    "job": "manager"
}
], 
index=["Employee4","Employee5"])
df=pd.concat([df,new_rows])

print(df)
