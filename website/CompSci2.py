import pandas as pd
import matplotlib.pyplot as plt

#remove all rows with NULL values
import csv
df = pd.read_csv('Data 2.csv')
df.dropna(inplace = True)
print(df.to_string())

#return new data frame with no empty cells
df = pd.read_csv('Data 2.csv')
new_df = df.dropna()
print(new_df.to_string())

#make new excel file with just population
def year2018():
    df1 = df.iloc[0:30]
    print(df1)
    df1.to_csv("population.csv", index = False)
year2018()
#make new excel file on births registered
def year2019():
    df1 = df.iloc[30:60]
    print(df1)
    df1.to_csv("births registered.csv", index = False)
year2019()
#make new excel file on deaths registered
def year2020():
    df1 = df.iloc[60:90]
    print(df1)
    df1.to_csv("deaths registered.csv", index = False)
year2020()
