import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as os
from flask import Flask, render_template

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

#bar chart with matplotlib
x = []
y = []
with open ('population.csv','r')as csvfile:
    plots = csv.reader(csvfile)
    for row in plots:
        x.append(row[1])
        y.append(row[4])
plt.bar(x, y, color='g',width=0.35)
plt.xlabel('Quarter')
plt.ylabel('VALUE')
plt.show()

#bar chart with matplotlib
x = []
y = []
with open ('births registered.csv','r')as csvfile:
    plots = csv.reader(csvfile)
    for row in plots:
        x.append(row[1])
        y.append(row[4])
plt.bar(x, y, color='g',width=0.35)
plt.xlabel('Quarter')
plt.ylabel('VALUE')
plt.show()

#bar chart with matplotlib
x = []
y = []
with open ('deaths registered.csv','r')as csvfile:
    plots = csv.reader(csvfile)
    for row in plots:
        x.append(row[1])
        y.append(row[4])
plt.bar(x, y, color='g',width=0.35)
plt.xlabel('Quarter')
plt.ylabel('VALUE')
plt.show()


#line graph through matplotlib
x = []
y = []

with open ("population.csv","r")as csvfile:
    plots = csv.reader(csvfile)
    for row in plots:
        for column in plots:
            x.append(0)
            y.append(1)

df = pd.read_csv('population.csv')
df.plot()
plt.title('Registered Population')
plt.show()

#line graph through matplotlib
x = []
y = []

with open ("births registered.csv","r")as csvfile:
    plots = csv.reader(csvfile)
    for row in plots:
        for column in plots:
            x.append(0)
            y.append(1)

df = pd.read_csv('births registered.csv')
df.plot()
plt.title('Births Registered ')
plt.show()

#line graph through matplotlib
x = []
y = []

with open ("deaths registered.csv","r")as csvfile:
    plots = csv.reader(csvfile)
    for row in plots:
        for column in plots:
            x.append(0)
            y.append(1)

df = pd.read_csv('deaths registered.csv')
df.plot()
plt.title('Deaths Registered ')
plt.show()

#flask app 
app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/index2')
def index2():
    population_df = pd.read_csv("population.csv")
    #create an line chart 
    fig = px.line(population_df, x="Quarter", y="VALUE", title="Population Growth Over Time")
    #width and height of the graph
    fig.update_layout(width=800,  height=600,)
    #convert plotly figure to HTML for embedding
    graph = fig.to_html(full_html=False)
    return render_template("index2.html", graph=graph)

@app.route('/births')
def births():
    births_df = pd.read_csv("births registered.csv")
    #create an line chart 
    fig = px.line(births_df, x="Quarter", y="VALUE", title="Births Registered Over Time")
    #width and height of the graph
    fig.update_layout(width=800, height=600,)
    #convert plotly figure to HTML for embedding
    graph = fig.to_html(full_html=False)
    return render_template("births.html", graph=graph)

@app.route('/deaths')
def deaths():
    deaths_df = pd.read_csv("deaths registered.csv")
    #create an line chart
    fig = px.line(deaths_df, x="Quarter", y="VALUE", title="Deaths Registered Over Time")
   #width and height of the graph
    fig.update_layout(width=800,  height=600) 
    #convert plotly figure to HTML for embedding
    graph = fig.to_html(full_html=False)
    return render_template("deaths.html", graph=graph)

@app.route('/pop_charts')
def pop_charts():
    population_df = pd.read_csv("population.csv")
    #create bar chart
    fig = px.bar(population_df, x='Quarter', y='VALUE', title="Population Growth Over Time")
    #width and height of the chart
    fig.update_layout(width=800, height=600)
    #convert figure to HTML for embedding
    chart = fig.to_html(full_html=False)
    return render_template("pop_charts.html", chart=chart)

@app.route('/births_charts')
def births_charts():
    population_df = pd.read_csv("births registered.csv")
    #create bar chart
    fig = px.bar(population_df, x='Quarter', y='VALUE', title="Births Registered Over Time")
    #width and height of the chart
    fig.update_layout(width=800, height=600)
    #convert figure to HTML for embedding
    chart = fig.to_html(full_html=False)
    return render_template("births_charts.html", chart=chart)

@app.route('/deaths_charts')
def deaths_charts():
    population_df = pd.read_csv("deaths registered.csv")
    #create bar chart
    fig = px.bar(population_df, x='Quarter', y='VALUE', title="Deaths Rgistered Over Time")
    #width and height of the chart
    fig.update_layout(width=800, height=600)
    #convert figure to HTML for embedding
    chart = fig.to_html(full_html=False)
    return render_template("deaths_charts.html", chart=chart)

@app.route('/brief')
def brief ():
    return render_template("brief.html")

@app.route('/form')
def form ():
    return render_template("form.html")

app.run(debug=True, port=4731)
