import pandas as pd 

# series = a series in  a pandas  is a 1 dimensional labeled  array that can hold 
#         any data type . think of itt like a single column in  a spreada sheet (1-d)


# data=[100,102,104,202,204,205]
# series=pd.Series(data , index=["a","b","c","d","e","f"])

# #series.loc["c"]=200
# # print(series.loc["a"])


# print(series[series<= 200])



calories={'Day1':1750,'Day2':2100,'Day3':2500}

series=pd.Series(calories)
# series.loc["Day3"]+=500



print(series[series<=2000])

